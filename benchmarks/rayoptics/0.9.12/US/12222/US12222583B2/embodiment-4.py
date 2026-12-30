"""Miniature camera lens, 7 elements, 2.462 mm, f/2.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 4
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-29.622, -0.0089988, 0.0005504, -0.00040349, 0.00030408, -0.00014509, 4.0859e-05, -6.808e-06, 6.2147e-07, -2.3564e-08),
    4: (-5.4685, -0.0050176, -0.00062672, 0.00068762, -0.00039007, 0.00014035, -3.3213e-05, 5.0728e-06, -4.5433e-07, 1.8332e-08),
    5: (1.8977, 0.017202, -0.0052564, 0.0044939, -0.016339, 0.021719, -0.013393, 0.0027735, 0.0, 0.0),
    6: (-4.3159, 0.012978, 0.037018, -0.098993, 0.11944, -0.074066, 0.020973, -0.0022037, 0.0, 0.0),
    7: (21.464, -0.060978, 0.087736, -0.14072, 0.16527, -0.10903, 0.033463, -0.0015368, -0.0015001, 0.00025502),
    8: (0.471, -0.054161, 0.062055, -0.029615, 0.013205, -0.00011081, 0.0001742, -0.0011262, 0.00040481, -4.0909e-05),
    9: (49.809, 0.014409, -0.0013723, 0.0055993, -0.0015146, -0.0043264, 0.0040364, -0.0015618, 0.00028469, -1.9924e-05),
    10: (-90.0, -0.033865, 0.051193, -0.015691, -0.0050318, 0.0055741, -0.0020233, 0.00038241, -3.7255e-05, 1.4709e-06),
    11: (-17.963, -0.078374, 0.076884, -0.036742, 0.010268, -0.0016601, 0.00013241, -8.2644e-07, -5.887e-07, 2.7914e-08),
    12: (0.71888, -0.045569, 0.02749, -0.0088865, 0.0023535, -0.00045051, 5.3542e-05, -3.6867e-06, 1.3414e-07, -1.9891e-09),
    13: (-56.498, -0.13204, 0.032179, 0.0051382, -0.0072476, 0.0026496, -0.00049366, 4.9922e-05, -2.6005e-06, 5.4689e-08),
    14: (-5.7278, -0.093194, 0.037636, -0.010819, 0.0021524, -0.00029627, 2.7794e-05, -1.6837e-06, 5.8381e-08, -8.6755e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.974, 0.8, 1.918),  # 1
    (2.868, 2.871, None),
    (-9.585, 1.62, 1.72),
    (-3.878, 1.443, None),
    (2.652, 0.644, 1.5357),  # 5
    (-3.955, 0.05, None),
    (16.42, 0.36, 1.661),
    (3.214, 0.878, None),
    (-11.646, 0.35, 1.661),
    (779.502, 0.089, None),  # 10
    (8.189, 0.867, 1.5444),
    (-6.552, 0.687, None),
    (14.403, 0.57, 1.661),
    (3.082, 0.2, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.76, None),  # 16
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
