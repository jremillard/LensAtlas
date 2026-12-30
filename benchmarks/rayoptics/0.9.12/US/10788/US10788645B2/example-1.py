"""Projection lens with an image inside, 22 elements, 8.14 mm, f/1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.41  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.5261091, 0.0012033129, -2.7182578e-05, -2.4970042e-06, 1.6184806e-07, -9.5130258e-10, -1.5000665e-10, 3.0304311e-12, 6.3970435e-14, -2.3172076e-15, -8.1214576e-18, 8.916751e-19, -3.2130984e-21, -1.8988201e-22, 1.4364312e-24, 2.1405975e-26, -2.1856781e-28, -1.0004767e-30, 1.2239178e-32),
    2: (-2.5999956, 0.0015389718, -7.8378708e-05, 1.4054005e-06, -4.7077089e-08, 4.5030417e-09, -4.7172479e-11, -5.4243296e-12, 7.4885045e-14, 4.2481517e-15, -6.6502567e-17, -1.7728178e-18, 2.5194051e-20, 6.0896317e-22, -9.7268968e-24, -2.885402e-26, 1.6969047e-28, 1.4892222e-29, -1.0866246e-31),
    23: (-2.3409349, 5.3804722e-05, 2.4409327e-06, -4.2475731e-07, 7.2168147e-08, -3.6858507e-09, -1.0647476e-10, 1.2584491e-11, -7.3755652e-14, -1.7188186e-14, 3.0812973e-16, 1.2375231e-17, -3.2719138e-19, -4.8309791e-21, 1.7445324e-22, 9.4770172e-25, -4.8049001e-26, -7.1315541e-29, 5.4427362e-30),
    24: (-2.076807, 3.4650787e-05, 8.8757471e-06, -1.3774039e-06, 1.5892915e-07, -6.5216503e-09, -2.0986493e-10, 2.7278845e-11, -5.8756713e-13, -2.8777137e-14, 1.7753126e-15, -1.1478835e-17, -1.70934e-18, 4.6237369e-20, 4.9236128e-22, -3.4310897e-23, 1.9286105e-25, 8.5177819e-27, -1.067772e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-48.4926, 6.2002, 1.53158),  # 1
    (-449.2226, 15.999, None),
    (121.2137, 2.5991, 1.80518),
    (33.3183, 11.6117, None),
    (88.6084, 1.7991, 1.59282),  # 5
    (28.5937, 21.0637, None),
    (-38.669, 1.451, 1.497),
    (219.0232, 3.0849, None),
    (-162.9056, 12.4594, 1.72916),
    (-42.0949, 6.5365, None),  # 10
    (-37.8099, 3.1931, 1.59282),
    (-308.0501, 1.6869, None),
    (594.1154, 18.3699, 1.6516),
    (-53.3711, 6.0566, None),
    (124.1465, 5.4021, 1.92286),  # 15
    (843.3282, 73.6239, None),
    (82.2247, 12.4292, 1.48749),
    (-99.0895, 6.4887, None),
    (-176.3947, 12.2978, 1.72916),
    (-35.7816, 1.6991, 1.80518),  # 20
    (45.0376, 23.0093, 1.497),
    (-50.5098, 9.5947, None),
    (-45.7771, 6.799, 1.58313),
    (-37.2443, 38.4349, None),
    (172.8351, 13.0008, 1.80518),  # 25
    (-267.5544, 118.789, None),
    (15750.0279, 6.0004, 1.72151),
    (64.0753, 21.1627, 1.5168),
    (-88.9712, 15.4128, None),
    (77.2348, 12.4498, 1.6968),  # 30
    (-226.8618, 28.773, None),
    (36.873, 0.9954, 1.68893),
    (24.5222, 24.8054, None),
    (-21.3632, 0.9491, 1.738),
    (444.5407, 0.2, None),  # 35
    (1322.1158, 8.2991, 1.59282),
    (-29.8225, 0.199, None),
    (682.2252, 10.4991, 1.497),
    (-35.7914, 23.9097, None),
    (137.6836, 6.7991, 1.92286),  # 40
    (-192.9054, 21.269, None),
    (0.0, 42.694, 1.51633),
    (0.0, 0.3442273, None),  # 43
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
