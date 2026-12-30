"""Miniature camera lens, 6 elements, 4.464 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.4860443, -0.05228226, 0.2272512, -0.4488526, 0.5194808, -0.3162373, 0.1247383, -0.06610419, 0.03052971),
    3: (0.0, -0.001759574, -0.02830239, 0.06295776, -0.00900561, -0.01907486, -0.005204214, 0.009972907, -0.001950937),
    4: (-5.915803, 0.03411811, -0.2889386, 0.6537888, -0.9704512, 0.9610967, -0.6106226, 0.2136715, -0.03794279),
    5: (-20.85191, 0.05527058, -0.08075274, 0.5598232, -1.226838, 1.351893, -0.7849332, 0.2099441, -0.01486701),
    6: (1.598139, 0.03114726, -0.09699387, -0.08037441, 0.5384692, -0.8074963, 0.5306347, -0.1245342, 4.126426e-05),
    7: (0.0, -0.1893655, 0.9133743, -2.685346, 4.783731, -5.591039, 4.235805, -1.920355, 0.3993472),
    8: (5.794719, -0.01683145, 0.03377313, 0.05772894, -0.3292496, 0.4147531, -0.2177597, 0.03010953, 0.003864735),
    9: (-11.94277, 0.2843494, -0.3934877, -0.0821097, 0.2839862, -0.130496, 0.04672722, -0.02304395, 0.004803991),
    10: (-38.16815, 0.3296948, -0.2103225, -0.2340913, 0.1302677, 0.05757226, -0.03104894, -0.004373892, 0.002417269),
    11: (-51.00001, 0.2004386, -0.1219345, -0.1251501, 0.05844234, 0.02517882, -0.01055096, -0.001583451, 0.000639432),
    12: (0.0, 0.1674636, -0.4903304, 0.2686648, -0.004285135, -0.04452678, 0.02141531, -0.00526318, 0.0005601866),
    13: (-7.18548, 0.05691795, -0.2606303, 0.2277898, -0.08013343, 0.001036812, 0.008095976, -0.00244508, 0.0002400271),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.169, None),  # 1
    (1.8779, 0.65, 1.53391),
    (16.7496, 0.1, None),
    (5.1228, 0.35, 1.63351),
    (2.2273, 0.291, None),  # 5
    (4.9917, 0.552, 1.53391),
    (67.8269, 0.404, None),
    (-6.6614, 0.86, 1.53391),
    (-1.3436, 0.108, None),
    (-2.0897, 0.459, 1.63351),  # 10
    (-3.6142, 0.242, None),
    (-65.3422, 0.614, 1.53391),
    (1.5538, 0.7, None),
    (0.0, 0.11, 1.51633),
    (0.0, 0.084, None),  # 15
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
