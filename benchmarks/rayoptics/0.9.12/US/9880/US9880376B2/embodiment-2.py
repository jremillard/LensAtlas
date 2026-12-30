"""Zoom lens, 13 elements, 9.47 to 90.54 mm, f/2.88 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # entrance pupil diameter, d5, d11, d21, d23
    1: (3.28819, 0.88, 19.84, 4.48, 3.71),
    2: (7.52263, 19.91, 5.65, 10.71, 13.87),
    3: (15.6915, 33.41, 0.35, 11.23, 20.47),
}

ASPHERES = {  # surface: K, A4
    12: (-0.850368, 1.36385e-05),
    13: (-10038.2, 4.51561e-06),
    18: (-3.72187, 4.33347e-05),
}  # fmt: skip


def rows(d5, d11, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (57.406, 1.38, 1.90366),  # 1
        (34.849, 4.71, 1.497),
        (337.524, 0.17, None),
        (38.962, 3.96, 1.59522),
        (347.617, d5, None),  # 5
        (25449.906, 0.79, 1.83481),
        (9.857, 4.7, None),
        (-25.748, 0.6, 1.59522),
        (27.61, 0.17, None),
        (18.412, 1.8, 1.95906),  # 10
        (52.779, d11, None),
        (13.033, 1.96, 1.76802),
        (-602.983, 0.42, None),
        (8.828, 2.16, 1.497),
        (39.399, 0.72, 1.69895),  # 15
        (7.024, 3.38, None),
        (0.0, 5.44, None),
        (19.947, 2.55, 1.58313),
        (-14.028, 0.17, None),
        (-13.916, 0.6, 2.001),  # 20
        (-24.185, d21, None),
        (-25.187, 0.61, 1.497),
        (153.49, d23, None),
        (16.153, 3.56, 1.497),
        (127.84, 2.6, None),  # 25
        (0.0, 2.93, 1.51633),
        (0.0, 1.0, None),  # 27
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
lens = build(table, epd=epd, angle=40.5)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
print(json.dumps(out))
