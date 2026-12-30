"""Zoom lens, 6 elements, 4.348 to 12.206 mm, f/3.46 to 6.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d8, d13
    1: (0.95, 7.6, 2.0),
    2: (2.603, 2.687, 5.26),
    3: (0.96, 1.229, 8.361),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (2.312882, -0.0004692146, 3.851697e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.716302, -3.676289e-05, -3.737482e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-42.51369, -0.001685059, -8.398551e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (56.82753, -0.003446558, 1.28889e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-0.7804816, 0.002211298, 0.0002392996, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-2.956274, 0.0004760735, 0.0001790089, 6.582276e-05, 5.631601e-08, 0.0, 0.0, 0.0),
    13: (1.002572, 0.005120206, 0.001271446, 8.629448e-05, -2.241258e-05, -2.431634e-05, -1.512805e-05, -4.710862e-06),
    14: (-2.128425, -0.001271118, 0.0009060079, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-5.954339, -0.004565401, 0.0008930374, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (13.5, 0.7, 1.5247),  # 1
        (6.2, 1.9, None),
        (0.0, 6.3, 1.84666),
        (0.0, d4, None),
        (16.802, 1.0, 1.6209),  # 5
        (-36.26, 0.35, None),
        (-5.639, 0.5, 1.618),
        (26.291, d8, None),
        (0.0, 0.104, None),
        (2.485, 1.6, 1.497),  # 10
        (-8.539, 0.1, None),
        (6.652, 0.52, 1.585),
        (2.691, d13, None),
        (-10.017, 0.9, 1.5247),
        (-10.883, 0.32, None),  # 15
        (0.0, 0.3, 1.51633),
        (0.0, 4.6907, None),  # 17
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
print(json.dumps(out))
