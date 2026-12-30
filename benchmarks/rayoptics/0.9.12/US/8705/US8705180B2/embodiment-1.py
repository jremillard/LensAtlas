"""Zoom lens, 11 elements, 16.146 to 53.852 mm, f/3.59 to 5.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.81  # no value depends on it

POSITIONS = {  # d3, d9, d11, d17, d21, d25
    1: (0.43999, 2.90306, 17.67216, 5.29575, 27.52876, 0.500004),
    2: (6.06511, 3.44128, 7.91475, 2.7518, 40.70828, 0.499977),
    3: (16.38637, 4.32097, 2.59996, 1.65, 54.51902, 0.49993),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.12571e-05, 1.21899e-07, 2.76874e-09, -4.516e-11, 1.38009e-13),
    7: (0.0, -4.98762e-05, 3.0271e-07, -1.83352e-09, -4.9553e-12, 0.0),
    13: (0.0, -2.23034e-05, -3.30061e-08, 1.96596e-09, -4.33079e-11, 0.0),
    14: (0.0, -6.86789e-06, 1.59127e-07, -8.05125e-10, -2.46291e-11, 0.0),
    18: (-4.76959, -2.06414e-06, -1.71695e-07, -2.33143e-09, 6.08643e-12, 0.0),
    19: (0.25043, 3.72591e-05, -4.11291e-08, -2.02648e-09, 3.86766e-12, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d17, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (35.22784, 1.3, 1.84666),  # 1
        (25.43981, 5.58108, 1.6968),
        (161.9573, d3, None),
        (66.68463, 0.97007, 2.001),
        (10.93, 6.3183, None),  # 5
        (-29.18377, 0.8, 1.6935),
        (26.19043, 0.09955, None),
        (25.80601, 4.24896, 1.84666),
        (-27.6306, d9, None),
        (-20.24167, 0.8, 1.603),  # 10
        (-50.23484, d11, None),
        (0.0, 1.45001, None),
        (15.31467, 3.43574, 1.51633),
        (-38.17926, 0.1, None),
        (21.44923, 3.9318, 1.53172),  # 15
        (-17.87906, 1.45, 1.834),
        (19.58694, d17, None),
        (19.29863, 4.94809, 1.58913),
        (-19.58674, 0.23493, None),
        (48.01352, 0.80173, 1.90366),  # 20
        (16.49362, d21, None),
        (0.0, 0.7, 1.5377),
        (0.0, 1.5, None),
        (0.0, 0.7, 1.5),
        (0.0, d25, None),  # 25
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
