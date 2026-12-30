"""Zoom lens, 6 elements, 6.19 to 17.64 mm, f/2.85 to 5.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (11.16, 8.21, 0.56, 0.486722),
    2: (5.33, 9.8, 2.55, 0.495298),
    3: (1.78, 12.36, 5.54, 0.496355),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000782797, -7.18976e-05, 3.22348e-06, -7.59471e-08, 7.7769e-10),
    2: (0.0, 0.000190536, -8.43473e-05, -6.10606e-07, 1.61082e-07, -7.00566e-09),
    5: (0.0, -0.000706187, -3.16002e-05, 8.55596e-07, 0.0, 0.0),
    6: (0.0, 0.000856975, -3.376e-05, 1.82367e-06, 0.0, 0.0),
    11: (0.0, -0.00901811, -0.000870067, 0.000247691, -2.99488e-05, 1.23503e-06),
    12: (0.0, -0.0103986, 0.000239313, 2.38336e-05, -3.69932e-06, 1.31519e-07),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (61.016, 0.72, 1.8208),  # 1
        (4.806, 1.93, None),
        (8.46, 1.22, 1.94595),
        (13.072, d4, None),
        (7.706, 1.64, 1.5924),  # 5
        (-7.637, 1.28, None),
        (-10.719, 0.76, 2.0816),
        (29.095, 1.08, None),
        (-453.821, 1.33, 1.5168),
        (-5.389, d10, None),  # 10
        (-35.792, 1.2, 1.5247),
        (15.795, d12, None),
        (0.0, 0.64, 1.54892),
        (0.0, 0.64, None),
        (0.0, 0.64, 1.5168),  # 15
        (0.0, d16, None),  # 16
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
