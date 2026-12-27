"""US9810889B2/example-4: zoom lens, 14 elements, 17.69 to 50.95 mm, f/2.89 to 4.28. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d18, d23
    1: (17.69, 2.89, 0.6, 13.43, 3.8, 3.3),
    2: (30.02, 3.56, 12.5, 6.41, 2.14, 12.63),
    3: (50.95, 4.28, 25.24, 1.43, 1.47, 22.62),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (0.0, 2.4640831e-04, -4.6532459e-04, 9.980179e-05, -9.2259237e-06, -1.083554e-07, 4.0957254e-08, 2.8244812e-09, -3.1974131e-11, -1.5066109e-11, -1.6675773e-12, -6.2441104e-14, -3.9399543e-15, -3.8066176e-16, 1.3843763e-17, -1.0673607e-17, 4.7120238e-18, 4.1399422e-19, -6.0649421e-20),
    7: (0.0, -8.4820224e-05, -2.8716105e-04, 4.709552e-05, -1.3199481e-06, -6.0159357e-07, 4.6193052e-09, 7.4729236e-09, 5.7904755e-10, -1.8531924e-11, -9.4180441e-12, -1.0567125e-12, -1.2568923e-14, 9.9189344e-15, 1.6916768e-15, 8.2930896e-17, -1.5311859e-17, -2.4938147e-18, 1.9236998e-19),
    11: (0.0, 6.9504947e-05, -1.0476109e-04, 4.7950421e-05, -7.4600493e-06, -1.9842266e-06, 8.8880919e-07, -9.8765457e-08, 3.502394e-09, -9.8501298e-10, -3.1131414e-12, 2.4900325e-11, 3.5380198e-12, -2.5044904e-13, -5.0462625e-14, -1.1694978e-14, -4.3852946e-16, 4.5807825e-16, -2.4150453e-17),
    12: (0.0, 1.8068877e-04, -3.5228243e-05, -2.9155959e-05, 2.7174731e-05, -6.0818261e-06, 2.2859437e-07, -1.7457549e-09, 2.1243644e-08, -3.8251262e-10, -5.1671466e-10, -7.7813389e-11, 7.442341e-12, 6.1476856e-12, -8.0024188e-13, -1.281927e-14, -1.4374357e-15, 1.2717259e-15, -7.719794e-17),
    19: (0.0, 6.5171501e-05, -1.1602404e-04, 4.052578e-05, -7.0553306e-06, 5.7849615e-07, -7.743137e-08, 2.4351767e-08, -2.5142394e-09, 3.1899155e-11, -2.5484147e-11, 5.8414118e-12, -9.3639327e-14, -3.9077266e-14, 2.183755e-15, 1.6122368e-17, -6.6941192e-19, -8.8299736e-19, 5.9204723e-20),
    20: (0.0, 4.9482744e-05, -1.7778935e-05, 1.2331045e-05, -3.1868741e-06, 1.0458084e-06, -1.8546318e-07, 7.6816669e-09, 7.0654506e-10, 3.0988512e-10, -4.8593685e-11, -2.5083733e-12, -2.2276873e-13, 1.8416565e-13, -1.3141527e-14, -8.3988939e-17, 5.2053693e-18, 1.2975583e-18, -4.6653616e-21),
}  # fmt: skip


def rows(d3, d9, d18, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.8895, 1.35, (1.92286, 18.9)),  # 1
        (39.2609, 6.01, (1.804, 46.58)),
        (256.7253, d3, None),
        (61.462, 1.0, (1.6968, 55.53)),
        (11.0289, 7.0, None),  # 5
        (-75.0344, 1.05, (1.6779, 54.89)),
        (32.1704, 0.1, None),
        (27.1051, 2.2, (1.92286, 18.9)),
        (85.4713, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (20.8701, 2.8, (1.8061, 40.73)),
        (-93.1175, 0.43, None),
        (-38.4263, 0.7, (1.64769, 33.79)),
        (16.3959, 4.01, (1.497, 81.54)),
        (-16.3959, 2.3, None),  # 15
        (-23.945, 2.2, (2.001, 29.13)),
        (-13.9403, 0.71, (1.62588, 35.7)),
        (38.7865, d18, None),
        (25.7224, 4.0, (1.58313, 59.38)),
        (-27.871, 3.24, None),  # 20
        (1316.0826, 0.8, (1.762, 40.1)),
        (17.9998, 2.76, (1.5168, 64.2)),
        (52.5002, d23, None),
        (68.0585, 3.7, (1.755, 52.32)),
        (-1197.8554, 11.77, None),  # 25
        (0.0, 2.85, (1.5168, 64.2)),
        (0.0, 4.17, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
