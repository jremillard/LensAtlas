"""Wide-angle lens, 5 elements, 3.12 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.1334792, 0.02295601, -0.1410818, 0.2098748, -0.157352, 0.0332782, 0.0, 0.0, 0.0),
    2: (0.0, 0.3058968, -0.6711145, 11.64009, -94.53852, 450.6956, -1304.299, 2266.727, -2177.051, 889.8162),
    4: (0.0, -0.01892492, 0.7501182, -6.402318, 30.57669, -92.1211, 181.3253, -233.6367, 184.4469, -67.81784),
    5: (1.74641, 0.05182789, -0.115275, -0.2316585, 3.674273, -14.01578, 27.06647, -28.35258, 14.84522, -2.712445),
    6: (0.0, -0.03306989, -0.3382294, 2.169433, -7.536808, 15.77996, -20.23681, 15.46434, -6.444942, 1.126122),
    7: (0.0, -0.03992342, -0.1527517, 0.8714041, -2.507971, 4.407528, -4.767566, 3.07845, -1.08705, 0.1612894),
    8: (6.068304, 0.0830208, -0.1763536, 0.4380733, -0.6503338, 0.5065726, -0.1140486, -0.104505, 0.07819471, -0.01586302),
    9: (-2.169597, -0.01699599, 0.05097816, -0.2538521, 0.4168812, -0.3866123, 0.2194066, -0.07561782, 0.01454651, -0.001194801),
    10: (-1.0, -0.115958, 0.2104862, -0.3485017, 0.3764438, -0.3027884, 0.1689337, -0.05893149, 0.0113, -0.0008999264),
    11: (-1.0, -0.2334144, 0.3798851, -0.3582282, 0.2028115, -0.07030909, 0.01493835, -0.001901549, 0.0001347087, -4.177995e-06),
    12: (-1.0, -0.1490019, 0.09101145, -0.01077048, -0.01526325, 0.01012611, -0.003071605, 0.0005104658, -4.445113e-05, 1.5835e-06),
    13: (-2.709576, -0.1738828, 0.1105296, -0.04546267, 0.01225291, -0.002181352, 0.0002532548, -1.840207e-05, 7.573144e-07, -1.339804e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.3214, 0.3278, 1.544),  # 1
    (3.0307, 0.2553, None),
    (0.0, 0.0554, None),
    (32.645, 0.6592, 1.544),
    (-1.617, 0.025, None),  # 5
    (6.0784, 0.357, 1.671),
    (3.1607, 0.5049, None),
    (-3.8464, 1.521, 1.535),
    (-0.9635, 0.02, None),
    (0.0, 0.43, 1.671),  # 10
    (0.0, 0.025, None),
    (9.8472, 0.6, 1.639),
    (1.159, 0.6, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.5095, None),  # 15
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
