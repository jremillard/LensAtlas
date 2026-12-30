"""Zoom lens, 13 elements, 5.92 to 57.19 mm, f/3.5 to 5.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d14, d19, d22, d24
    1: (0.56, 15.49, 8.02, 1.4, 3.94, 8.8),
    2: (10.49, 5.33, 0.83, 4.31, 4.89, 12.12),
    3: (18.34, 1.03, 0.94, 8.92, 10.61, 1.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -3.72162e-06, -8.21416e-08, -7.5929e-10, -3.86636e-12),
    5: (0.0, 6.32385e-06, -1.23106e-07, -7.39925e-10, 9.42069e-13),
    7: (0.0, -0.000194793, 2.03756e-06, -4.21904e-08, -2.05749e-09),
    15: (0.148, -0.000153405, 1.14566e-06, -2.68332e-08, -6.5557e-10),
    16: (0.0, 0.000188758, 2.90402e-06, -8.02417e-08, 2.85326e-10),
    23: (0.0, -0.000231264, 8.09133e-06, -4.77171e-07, 1.2927e-08),
    24: (0.0, -0.000102238, 4.65634e-06, -3.32015e-07, 9.70259e-09),
}  # fmt: skip


def rows(d5, d10, d14, d19, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (633.665, 1.22, 1.84666),  # 1
        (50.33, 2.8, 1.48749),
        (-80.739, 0.15, None),
        (19.524, 3.17, 1.58913),
        (14313.525, d5, None),  # 5
        (-229.738, 0.84, 1.7432),
        (7.215, 2.69, None),
        (-16.087, 0.78, 1.72916),
        (23.566, 1.56, 1.92286),
        (365.979, d10, None),  # 10
        (0.0, 1.0, None),
        (98.169, 1.22, 1.83481),
        (-58.012, 10.3, None),
        (0.0, d14, None),
        (10.954, 4.87, 1.497),  # 15
        (-10.658, 0.15, None),
        (-24.588, 0.75, 1.883),
        (31.642, 1.97, 1.6727),
        (-45.379, d19, None),
        (29.701, 3.06, 1.497),  # 20
        (-14.406, 0.7, 1.90366),
        (20.241, d22, None),
        (88.742, 2.54, 1.58313),
        (-13.428, d24, None),
        (0.0, 0.85, 1.54771),  # 25
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 28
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
