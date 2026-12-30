"""Camera lens, 7 elements, 17.21 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.85  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0336, 0.00029973, 0.00019007, -0.00017048, 0.00012537, -5.272e-05, 1.3684e-05, -2.1339e-06, 1.8446e-07, -6.7753e-09),
    2: (0.7624, -0.0047203, 0.0075723, -0.0053085, 0.0019279, -0.00037517, 3.2541e-05, 8.6783e-07, -3.8847e-07, 2.0915e-08),
    3: (3.6407, -0.002955, 0.007448, -0.0050828, 0.001884, -0.00040865, 5.288e-05, -3.8598e-06, 1.3421e-07, -2.1703e-09),
    4: (-0.0542, 0.00035141, 0.0016387, -0.00054792, 8.1114e-05, 2.3806e-05, -1.279e-05, 2.7406e-06, -3.0687e-07, 1.4089e-08),
    5: (90.7813, -0.012005, 0.00029767, 8.0695e-06, -1.2709e-05, -1.33e-06, 2.777e-06, -6.27e-07, 4.8941e-08, -1.4342e-09),
    6: (96.4312, -0.01025, 0.00047845, -0.00013536, 0.00010505, -4.9152e-05, 1.4119e-05, -2.3598e-06, 2.0891e-07, -7.7932e-09),
    7: (18.7432, -0.0051034, 0.00063543, -0.00028019, 8.5568e-05, -1.7113e-05, 2.3534e-06, -1.9502e-07, 8.632e-09, -1.5728e-10),
    8: (5.3511, -0.0074986, 0.00017628, -0.00019866, 4.9205e-05, -7.8484e-06, 1.0048e-06, -8.8874e-08, 4.6574e-09, -1.0573e-10),
    9: (-90.3559, 0.0019958, -0.0010009, 7.5915e-05, 1.268e-05, -5.4231e-06, 8.4439e-07, -6.9375e-08, 2.9478e-09, -5.0749e-11),
    10: (-99.0, -0.022012, 0.0040304, -0.00042093, 3.9633e-05, -3.2703e-06, 1.8354e-07, -5.9805e-09, 9.8117e-11, -5.8413e-13),
    11: (-0.4124, -0.02593, 0.0021932, -0.00014914, 1.8733e-05, -1.9854e-06, 1.2001e-07, -4.0367e-09, 7.1273e-11, -5.1679e-13),
    12: (-3.8646, 0.011415, -0.0031059, 0.00059985, -6.5789e-05, 4.3638e-06, -1.8256e-07, 4.7682e-09, -7.1626e-11, 4.7527e-13),
    13: (-1.142, 0.00836, -0.0013969, 0.0003398, -4.0812e-05, 2.7127e-06, -1.0776e-07, 2.5639e-09, -3.3816e-11, 1.8982e-13),
    14: (-0.0147, -0.010393, 0.00088533, -6.9968e-05, 4.4834e-06, -2.1758e-07, 7.4167e-09, -1.62e-10, 1.9932e-12, -1.0429e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.4188, 1.332, 1.55),  # 1
    (12.3296, 0.0211, None),
    (10.4557, 0.4247, 1.67),
    (5.7768, 0.7255, None),
    (27.475, 0.7222, 1.67),  # 5
    (32.5561, 2.0248, None),
    (-16.1196, 1.0981, 1.55),
    (-15.3968, 0.5667, None),
    (-29.0056, 0.7267, 1.55),
    (-25.6474, 0.2495, None),  # 10
    (5.9292, 0.8315, 1.55),
    (-5.1798, 0.3082, None),
    (-3.9159, 0.7136, 1.54),
    (7.0339, 8.3334, None),  # 14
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
