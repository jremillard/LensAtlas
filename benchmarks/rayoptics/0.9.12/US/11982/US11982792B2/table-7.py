"""Wide-angle lens, 6 elements, 2.73 mm, f/2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.1275, -0.15755, 4.896, -56.946, 400.39, -1723.9, 4448.0, -6302.3, 3761.1),
    2: (99.0, -0.3293, 0.61988, 2.9096, -43.813, 305.43, -1229.3, 2929.5, -3844.6, 2147.9),
    3: (0.1654, -0.37534, 1.062, -7.9935, 65.969, -365.73, 1296.6, -2815.6, 3402.4, -1748.3),
    4: (0.0, -0.057469, -0.51015, 3.0273, -12.48, 32.667, -54.432, 54.177, -28.589, 5.4945),
    5: (-0.0214, -0.17684, 0.010787, 0.47105, -1.4987, 3.0221, -4.2057, 3.8138, -2.0009, 0.45454),
    6: (0.0, -0.22561, 0.23677, -0.45057, 0.853, -1.1812, 1.0221, -0.50258, 0.12039, -0.010106),
    7: (1.5023, -0.47016, 1.5214, -5.5798, 13.919, -22.408, 23.034, -14.472, 5.0584, -0.75658),
    8: (0.0, -0.54613, 1.1126, -0.75349, -5.981, 23.904, -44.901, 47.956, -24.294, -6.1556),
    9: (0.0, -0.19126, 0.16724, -0.9146, 10.982, -47.463, 109.51, -155.43, 142.79, -85.163),
    10: (-1.0046, 1.3743, -5.9928, 22.83, -68.654, 157.28, -270.92, 349.66, -337.86, 243.25),
    11: (0.0, -0.33789, 0.42711, -0.25812, -0.38631, 1.019, -1.1357, 0.80404, -0.39714, 0.14071),
    12: (-4.4161, -0.16263, 0.28489, -0.41626, 0.41244, -0.28542, 0.14213, -0.051736, 0.013836, -0.0027085),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-357.3256, 0.2503, 1.62),  # 1
    (72.5982, 0.0351, None),
    (6.4312, 0.5203, 1.55),
    (-1.5735, 0.035, None),
    (3.0069, 0.2335, 1.67),  # 5
    (1.5365, 0.3456, None),
    (5.1302, 0.23, 1.62),
    (2.6321, 0.2257, None),
    (-4.2457, 0.7877, 1.55),
    (-0.5852, 0.035, None),  # 10
    (2.4735, 0.36, 1.54),
    (0.5117, 0.5696, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5328, None),  # 14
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
