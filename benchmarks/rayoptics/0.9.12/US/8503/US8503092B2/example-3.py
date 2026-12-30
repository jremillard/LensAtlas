"""Zoom lens, 10 elements, 9.06 to 25.4 mm, f/2.89 to 5.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # entrance pupil diameter, d6, d7, d17, d23
    1: (3.13307, 15.59672, 9.13979, 10.35627, 0.883775),
    2: (4.37347, 0.88573, 6.57142, 20.43181, 0.884017),
    3: (4.99497, 0.76426, 1.19999, 29.41144, 0.884185),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-0.503, 7.9645e-06, 1.0622e-07),
    8: (0.0, -4.7299e-05, -1.5823e-07),
    18: (0.0, 2.0056e-06, 7.6237e-08),
}  # fmt: skip


def rows(d6, d7, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (39.9468, 1.5, 1.8061),  # 1
        (9.3127, 6.5, None),
        (134.4231, 1.0, 1.729157),
        (23.1778, 1.5, None),
        (19.8394, 3.3, 1.805181),  # 5
        (94.1569, d6, None),
        (0.0, d7, None),
        (28.2189, 0.5, 1.592014),
        (8.5125, 2.7, 1.618),
        (-30.6475, 1.0, None),  # 10
        (0.0, 0.8, None),
        (8.8356, 2.7, 1.772499),
        (156.245, 1.0, 1.800999),
        (8.1151, 1.2, None),
        (127.0139, 1.0, 1.882997),  # 15
        (7.6682, 2.8, 1.49782),
        (-14.1568, d17, None),
        (50.3497, 2.7, 1.603001),
        (-90.3109, 2.82, None),
        (0.0, 1.59, 1.51633),  # 20
        (0.0, 1.0, None),
        (0.0, 0.7, 1.51633),
        (0.0, d23, None),  # 23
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
lens = build(table, epd=epd, angle=44.6547)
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
