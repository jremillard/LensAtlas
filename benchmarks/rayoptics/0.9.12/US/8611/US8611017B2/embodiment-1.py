"""Zoom lens, 8 elements, 4.702 to 13.4 mm, f/3.65 to 5.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6

POSITIONS = {  # entrance pupil diameter, d3, d9, d12, d14
    1: (1.28928, 5.80334, 1.23307, 1.7475, 0.2),
    2: (1.95033, 3.35362, 3.88326, 0.86707, 0.8789),
    3: (2.49755, 0.40097, 5.82001, 0.58411, 2.17938),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.9888, 0.0032608, -8.4137e-05, 1.6779e-06, 0.0),
    2: (-2.7726, 0.006516, -0.00033294, 0.0, 0.0),
    3: (39.4145, 0.0024081, -6.8952e-05, -1.9995e-06, 0.0),
    4: (-0.2656, 0.0020473, 7.0232e-05, 0.00029689, -1.9357e-05),
    7: (-6.6415, -0.0044344, -0.001683, -0.00013342, -5.5023e-05),
    9: (-0.3699, 0.0056352, -0.00086901, 0.00075588, 0.0),
    10: (-2440000000.0, -0.0057928, -0.0005335, 5.1064e-05, 0.0),
    12: (-1.0895, -0.00045642, 0.00010424, 0.0, 0.0),
    13: (-1.2883, 0.010364, 0.0001369, -1.9207e-05, 0.0),
}  # fmt: skip


def rows(d3, d9, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-8.453, 0.5494, 1.54454),  # 1
        (8.4303, 0.5023, 1.63387),
        (22.7777, d3, None),
        (2.7282, 0.865, 1.54454),
        (-22300.0, 0.2, None),  # 5
        (0.0, 0.1574, None),
        (6.4867, 0.7613, 1.54454),
        (-281.4788, 0.4194, 1.63227),
        (3.4869, d9, None),
        (-141500.0, 1.2518, 1.54454),  # 10
        (-4.9634, 1.06, 1.60687),
        (-3.1693, d12, None),
        (-2.6481, 0.45, 1.53071),
        (-921.2656, d14, None),
        (0.0, 0.4, 1.51633),  # 15
        (0.0, 0.3996, None),  # 16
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
lens = build(table, epd=epd, angle=35.31)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
print(json.dumps(out))
