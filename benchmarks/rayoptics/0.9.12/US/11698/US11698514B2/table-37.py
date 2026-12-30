"""Miniature camera lens, 6 elements, 5.99 mm, f/2.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.3073, 0.0099287, -0.010432, 0.034218, -0.042234, 0.022188, 0.0065032, -0.014369, 0.0069181, -0.0011891),
    2: (25.5162, -0.0093698, 0.12521, -0.31245, 0.583, -0.77601, 0.67797, -0.36599, 0.11005, -0.014006),
    3: (-40.7049, -0.10075, 0.31474, -0.54727, 0.72126, -0.73934, 0.55999, -0.28668, 0.087218, -0.011705),
    4: (-70.236, 0.032687, -0.0061276, -0.017383, 0.28256, -1.0763, 1.894, -1.7908, 0.88322, -0.17968),
    5: (-12.0527, -0.079243, -0.26414, 2.8376, -15.853, 49.993, -97.733, 115.15, -74.765, 20.532),
    6: (-80.9933, -0.49353, 2.5116, -8.6382, 21.565, -38.077, 45.258, -34.81, 15.815, -3.224),
    7: (-46.166, -0.39627, 1.4764, -3.9645, 6.9696, -4.7557, -5.6819, 13.971, -10.719, 3.0289),
    8: (-17.756, -0.28207, 0.78352, -2.2224, 5.5853, -9.629, 11.024, -8.0553, 3.3745, -0.61147),
    9: (0.0, -0.0044976, -0.027501, 0.067876, -0.13775, 0.19499, -0.1519, 0.064175, -0.013925, 0.0012196),
    10: (0.0, -0.0015928, 0.011158, -0.038284, 0.048897, -0.040118, 0.023163, -0.0087563, 0.0018575, -0.00016382),
    11: (-18.9529, -0.047248, 0.03061, 0.00081571, -0.012172, 0.0075898, -0.0023291, 0.00039614, -3.5568e-05, 1.3151e-06),
    12: (0.0, -0.078521, 0.045765, -0.032076, 0.020736, -0.010044, 0.0031854, -0.00061998, 6.706e-05, -3.0394e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.524, 1.1555, 1.55),  # 1
    (-12.7481, 0.1208, None),
    (-9.6437, 0.24, 1.67),
    (3.8676, 0.6032, None),
    (-5.8185, 0.2666, 1.67),  # 5
    (-2.8022, 0.0536, None),
    (-6.6074, 0.24, 1.55),
    (4.262, 0.5861, None),
    (-10.5036, 0.2539, 1.55),
    (17.4262, 0.4781, None),  # 10
    (-20.0, 0.6756, 1.64),
    (-25.0, 0.0874, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.5692, None),  # 14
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
