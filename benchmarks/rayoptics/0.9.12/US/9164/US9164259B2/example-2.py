"""Zoom lens, 11 elements, 18 to 56 mm, f/3.55 to 4.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # entrance pupil diameter, d3, d8, d14, d16, d18, d22
    1: (5.07042, 0.5, 12.985, 2.491, 4.415, 0.955, 1.001798),
    2: (7.9375, 6.627, 4.996, 2.909, 3.996, 10.217, 1.006282),
    3: (12.3077, 19.439, 1.913, 4.905, 2.0, 18.089, 1.008317),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.82861e-05, -2.80618e-07, 9.22021e-09),
    11: (0.0, 7.34941e-05, -1.1092e-07, 7.4318e-09),
    15: (0.0, -0.000193234, -1.13457e-06, -2.45347e-08),
    16: (0.0, -0.00014168, -8.01688e-07, -9.50276e-09),
}  # fmt: skip


def rows(d3, d8, d14, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (42.371, 2.2, 1.84666),  # 1
        (27.997, 7.469, 1.7725),
        (208.393, d3, None),
        (98.898, 1.2, 1.834),
        (11.821, 10.174, None),  # 5
        (-82.294, 0.8, 1.56384),
        (13.917, 2.746, 1.84666),
        (54.287, d8, None),
        (0.0, 1.0, None),
        (11.292, 3.99, 1.58313),  # 10
        (-37.006, 1.579, None),
        (-38.215, 1.011, 1.72342),
        (8.307, 7.436, 1.497),
        (-14.821, d14, None),
        (-49.843, 3.518, 1.7433),  # 15
        (-19.928, d16, None),
        (-22.425, 1.0, 1.7859),
        (85.58, d18, None),
        (-628.884, 1.532, 1.90366),
        (-123.408, 12.0, None),  # 20
        (0.0, 3.0, 1.5168),
        (0.0, d22, None),  # 22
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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=38.27)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
