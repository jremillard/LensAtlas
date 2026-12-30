"""Projection lens with an image inside, 22 elements, 8.13 mm, f/1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.41  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.55204449, 0.0012607133, -2.171843e-05, -2.6234339e-06, 1.4304636e-07, -3.6094209e-10, -1.3242084e-10, 2.19616e-12, 5.8097335e-14, -1.7246111e-15, -9.5194866e-18, 6.5726828e-19, -1.4919729e-21, -1.3730387e-22, 8.8585495e-25, 1.5135518e-26, -1.3883387e-28, -6.9100103e-31, 7.7452078e-33),
    2: (0.500009, 0.0016413539, -8.2913849e-05, 3.4114968e-06, -2.3841913e-07, 9.315945e-09, 1.2151485e-10, -1.424681e-11, -2.704877e-14, 1.3788681e-14, -6.8283528e-17, -7.0274057e-18, 3.0306815e-20, 3.1334947e-21, -3.3819083e-23, -1.3614357e-25, -3.4860213e-27, 1.3308595e-28, -8.0139772e-31),
    23: (-1.41548632, 1.0822597e-05, 1.0361378e-05, -8.6728832e-07, 8.1268458e-08, -1.1806207e-09, -2.3403049e-10, 7.484371e-12, 2.9657866e-13, -1.2236223e-14, -2.4785762e-16, 1.054244e-17, 1.5819247e-19, -5.1844898e-21, -6.8091631e-23, 1.3987987e-24, 1.4742009e-26, -1.6678473e-28, -9.1136202e-31),
    24: (-2.3493368, -6.643713e-05, 2.935809e-05, -3.2849813e-06, 2.5413547e-07, -5.3318929e-09, -6.021017e-10, 4.8445929e-11, -8.609775e-13, -7.2735921e-14, 4.5626252e-15, -2.0267024e-17, -5.9993302e-18, 1.5211147e-19, 2.6728572e-21, -1.4331769e-22, 4.8164596e-25, 4.3955491e-26, -5.1789964e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-50.0846, 6.1844, 1.53158),  # 1
    (-66277735.5422, 15.999, None),
    (112.3405, 2.6071, 1.80518),
    (27.3446, 18.2944, None),
    (122.1697, 1.6491, 1.59282),  # 5
    (34.6524, 19.3179, None),
    (-32.3275, 1.451, 1.497),
    (-1614.6998, 2.5051, None),
    (-131.9557, 11.229, 1.804),
    (-39.0545, 7.4431, None),  # 10
    (-34.9439, 1.8628, 1.59282),
    (-117.9694, 1.0759, None),
    (-293.0357, 14.6459, 1.62299),
    (-45.0313, 2.6111, None),
    (115.3867, 5.1235, 1.92286),  # 15
    (512.3511, 76.2604, None),
    (62.4121, 11.9991, 1.48749),
    (-89.2805, 4.6139, None),
    (-284.2455, 11.0091, 1.6779),
    (-38.028, 1.5009, 1.80518),  # 20
    (34.7907, 22.509, 1.497),
    (-55.8399, 13.0404, None),
    (-54.6938, 6.799, 1.58313),
    (-41.3244, 30.5165, None),
    (104.3124, 10.7991, 1.80518),  # 25
    (-1103.758, 118.5767, None),
    (446.7084, 2.1507, 1.72151),
    (58.7486, 21.02, 1.5168),
    (-82.5776, 17.0415, None),
    (59.5839, 11.9997, 1.618),  # 30
    (-286.9645, 18.2421, None),
    (38.9391, 3.9112, 1.68893),
    (24.0257, 25.4323, None),
    (-21.1975, 0.951, 1.738),
    (263.2259, 0.2008, None),  # 35
    (418.6492, 8.4991, 1.59282),
    (-30.4689, 0.199, None),
    (-4993.347, 14.441, 1.497),
    (-36.0078, 23.0191, None),
    (125.6601, 6.8, 1.92286),  # 40
    (-217.8092, 21.269, None),
    (0.0, 42.694, 1.51633),
    (0.0, 0.3796551, None),  # 43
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
