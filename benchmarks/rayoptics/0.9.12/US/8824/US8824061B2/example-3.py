"""Zoom lens, 12 elements, 5.14 to 24.22 mm, f/4.1 to 5.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.26  # no value depends on it

POSITIONS = {  # d8, d15, d18, d23, d25, d27
    1: (0.3, 7.338, 5.648, 2.93, 6.161, -0.00074),
    2: (3.833, 3.805, 2.445, 2.754, 9.539, 0.003015),
    3: (6.612, 1.025, 1.043, 1.419, 12.277, 0.007706),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    7: (-2.1272629, 0.00018745107, -5.0123984e-05, 6.4405544e-05, 5.9791606e-06, -1.9751737e-06, -4.296089e-07, -2.4516723e-08, 9.7462311e-09, 3.2881291e-09, 6.0326041e-10, -5.8020955e-11, -3.4870894e-11, -6.3685481e-12, 1.2427995e-12),
    8: (-1.14811, 0.00050695474, -0.0006026798, 0.00024335514, -1.7028258e-05, -4.0478586e-06, -4.7443653e-07, 1.9486713e-08, 2.8974456e-08, 7.5473112e-09, 1.0322259e-09, -1.573176e-10, -1.294034e-10, -2.956787e-11, 8.3084615e-12),
    14: (-27.6504362, 0.0017572809, 0.00011815245, 0.0036830961, -0.0025480215, 0.00062223403, 0.0003922008, -0.00030528433, 3.5869779e-05, 2.73358e-05, -7.2901763e-06, 0.0, 0.0, 0.0, 0.0),
    15: (-14.2509059, -0.00011539163, 0.0020196714, -0.0034049277, 0.0030189443, -0.00090283751, -0.00031471918, 0.00015713172, 8.1528209e-05, -5.1096908e-05, 6.847288e-06, 0.0, 0.0, 0.0, 0.0),
    17: (-1.5905181, 0.00024218576, -0.00018281464, 0.00015031134, 7.4970402e-06, 2.1506648e-06, 1.7798298e-07, 1.463644e-08, 1.2563042e-09, 1.0101439e-10, 7.4497826e-12, 0.0, 0.0, 0.0, 0.0),
    18: (-10.0225102, 0.0001980861, -0.00039506247, 0.00034509416, -7.5861809e-05, 7.9795413e-06, 1.6268683e-06, 1.4839442e-07, 1.0039219e-08, 5.7586455e-10, 2.9510257e-11, 0.0, 0.0, 0.0, 0.0),
    22: (0.9594599, 0.0010475101, -0.0044640163, 0.0015214792, -0.00055155168, 2.3519428e-05, 1.3868629e-05, 8.4648886e-06, -2.600251e-06, -1.283408e-06, 3.5973041e-07, 0.0, 0.0, 0.0, 0.0),
    23: (-2.8716757, 0.0015715338, -0.0024994536, 0.0018133507, -0.00046367799, -5.8520647e-05, 3.330425e-05, 8.0860025e-06, 1.7361622e-06, -3.5015139e-06, 6.6836112e-07, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d15, d18, d23, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (-200.0, 0.6, 1.92286),  # 1
        (16.0654, 1.33, None),
        (0.0, 9.95, 1.7859),
        (0.0, 0.04, None),
        (0.0, 1.5, 1.603),  # 5
        (-19.863, 0.1, None),
        (9.7817, 2.0, 1.56865),
        (-29.1169, d8, None),
        (-24.9813, 0.54, 1.883),
        (4.727, 0.47, None),  # 10
        (9.818, 2.27, 1.84666),
        (-5.15, 0.53, 1.883),
        (10.3083, 0.3, None),
        (-30.6477, 0.87, 1.50957),
        (-15.677, d15, None),  # 15
        (0.0, 0.6, None),
        (7.1973, 1.2, 1.50957),
        (66.9432, d18, None),
        (5.1012, 3.05, 1.48749),
        (57.4813, 0.55, 2.00069),  # 20
        (6.079, 0.25, None),
        (5.915, 2.02, 1.50957),
        (-8.3039, d23, None),
        (27.7933, 0.55, 1.883),
        (8.0, d25, None),  # 25
        (0.0, 0.83, 1.5168),
        (0.0, d27, None),  # 27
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
