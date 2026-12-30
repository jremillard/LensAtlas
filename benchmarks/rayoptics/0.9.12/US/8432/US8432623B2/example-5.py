"""Zoom lens, 8 elements, 4.8 to 23.06 mm, f/3.4 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (14.05, 1.61, 2.28),
    2: (4.69, 7.04, 2.23),
    3: (0.15, 18.69, 3.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000231021, -2.23951e-06, 5.23239e-10, 0.0),
    2: (-1.201, 0.000340112, 8.65082e-06, -2.26912e-07, 0.0),
    6: (0.0, -2.80015e-05, 4.17046e-05, 1.26993e-06, 0.0),
    8: (0.0, 0.000994918, 0.000142001, 7.99058e-06, 0.0),
    11: (0.0, 0.0010862, -0.000260891, 2.94848e-05, 0.0),
    13: (0.0, 9.47444e-05, 1.94588e-06, 1.67866e-07, -9.17638e-09),
    14: (0.0, 0.00015, -3e-06, 0.0, 0.0),
    15: (0.0, -0.000832364, -8.82701e-05, 2.18968e-06, 0.0),
    16: (0.0, -5.77585e-05, -0.000178396, 1.08789e-05, -2.68616e-07),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-35.375, 0.85, 1.85135),  # 1
        (6.288, 1.5, None),
        (10.892, 1.8, 2.5),
        (17.744, d4, None),
        (0.0, 0.0, None),  # 5
        (5.033, 1.5, 1.85135),
        (21.321, 0.8, 1.902),
        (6.814, 0.3, None),
        (6.683, 1.58, 2.00069),
        (3.9, 1.8, 1.497),  # 10
        (-21.043, 0.5, None),
        (0.0, d12, None),
        (-100.0, 3.02, 1.8044),
        (-14.045, d14, None),
        (-9.8, 0.85, 1.497),  # 15
        (-57.344, 0.1, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 20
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
print(json.dumps(out))
