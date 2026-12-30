"""Projection lens with an image inside, 14 elements, 3.6 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-2.4999958, 0.0023946645, -6.1407254e-05, -4.0496047e-06, 2.4989445e-07, 9.2069235e-10, -3.3444491e-10, 3.1346345e-12, 2.5793211e-13, -4.1025473e-15, -1.230471e-16, 2.4076524e-18, 3.6897007e-20, -7.7006545e-22, -6.7652093e-24, 1.2979017e-25, 6.9211982e-28, -9.0321368e-30, -3.0219929e-32),
    2: (-1.011383152, 0.0026732962, -0.00012925596, 4.7574879e-05, -6.1606055e-06, 3.5967392e-07, -9.8607657e-09, 1.1297081e-10, 3.4415417e-13, -2.9506928e-13, 1.9314604e-14, -1.6059632e-16, -1.9079382e-17, 5.018984e-19, -2.6680865e-23, 2.2209735e-23, -7.0718241e-24, 1.6353785e-25, -1.1543377e-27),
    15: (-2.2568157, -0.00044285021, 0.00019280574, -1.8911857e-05, 4.6685926e-07, 4.8685096e-08, -2.9292324e-09, -6.9293615e-11, 6.777015e-12, 4.6173769e-14, -8.6192796e-15, -5.1069823e-18, 6.5478391e-18, -1.044829e-20, -2.9555063e-21, 5.5035485e-24, 7.3094425e-25, -8.5305775e-28, -7.6252023e-29),
    16: (-0.19634143, -0.00036112675, 0.00015655044, -8.7512885e-06, -4.1942113e-07, 6.966819e-08, -6.3218583e-10, -2.2701915e-10, 5.8263558e-12, 3.9036316e-13, -1.3427699e-14, -3.8656891e-16, 1.5803085e-17, 2.2283507e-19, -1.0363904e-20, -6.9681336e-23, 3.604427e-24, 9.1385801e-27, -5.1913539e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.2641, 5.3322, 1.53158),  # 1
    (-13.8257, 4.0185, None),
    (71.2012, 2.0601, 1.755),
    (15.4106, 17.6055, None),
    (-33.2885, 5.7369, 1.6485),  # 5
    (33.5835, 5.4599, None),
    (52.6156, 9.3362, 1.83481),
    (-52.779, 15.1774, None),
    (52.6476, 4.0002, 1.6779),
    (357.6832, 32.208, None),  # 10
    (75.7427, 17.1941, 1.59282),
    (-22.3113, 1.3006, 1.64769),
    (30.8865, 17.9113, 1.53775),
    (-51.8894, 4.4, None),
    (-33.1547, 4.501, 1.51007),  # 15
    (-26.5888, 36.5879, None),
    (106.126, 7.4338, 1.84666),
    (768.383, 188.755, None),
    (-6161.2774, 8.9741, 1.83481),
    (-138.5945, 132.5308, None),  # 20
    (52.8565, 0.999, 1.84666),
    (26.038, 7.6795, 1.59282),
    (-254.7677, 43.0595, None),
    (80.6, 4.4991, 1.84666),
    (-90.0705, 9.1, None),  # 25
    (0.0, 25.0, 1.51633),
    (0.0, 0.3933535, None),  # 27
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
