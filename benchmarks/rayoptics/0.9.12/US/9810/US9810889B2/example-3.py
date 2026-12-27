"""US9810889B2/example-3: zoom lens, 14 elements, 17.51 to 50.43 mm, f/2.9 to 4.33. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d18, d23
    1: (17.51, 2.9, 0.6, 14.22, 3.8, 3.3),
    2: (29.71, 3.58, 12.5, 6.85, 1.94, 12.8),
    3: (50.43, 4.33, 25.31, 1.55, 1.64, 22.92),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (0.0, 3.1558736e-04, -4.670425e-04, 9.9317849e-05, -9.2502292e-06, -1.0848628e-07, 4.096481e-08, 2.8247202e-09, -3.1970234e-11, -1.5066077e-11, -1.6675777e-12, -6.2441127e-14, -3.9399549e-15, -3.8066178e-16, 1.3843763e-17, -1.0673607e-17, 4.7120238e-18, 4.1399422e-19, -6.0649421e-20),
    7: (0.0, -2.755747e-05, -2.9070641e-04, 4.6031344e-05, -1.3409583e-06, -6.0235913e-07, 4.5962035e-09, 7.4724056e-09, 5.7903817e-10, -1.8532085e-11, -9.4180465e-12, -1.0567126e-12, -1.2568924e-14, 9.9189344e-15, 1.6916768e-15, 8.2930896e-17, -1.5311859e-17, -2.4938147e-18, 1.9236998e-19),
    11: (0.0, 7.2185172e-05, -9.6569219e-05, 4.7203097e-05, -7.462245e-06, -1.9840543e-06, 8.8881308e-07, -9.8765405e-08, 3.5023946e-09, -9.8501298e-10, -3.1131414e-12, 2.4900325e-11, 3.5380198e-12, -2.5044904e-13, -5.0462625e-14, -1.1694978e-14, -4.3852946e-16, 4.5807825e-16, -2.4150453e-17),
    12: (0.0, 1.7271343e-04, -2.3802858e-05, -3.0352871e-05, 2.7147506e-05, -6.0822822e-06, 2.2858819e-07, -1.7458213e-09, 2.1243643e-08, -3.8251261e-10, -5.1671466e-10, -7.7813389e-11, 7.442341e-12, 6.1476856e-12, -8.0024188e-13, -1.281927e-14, -1.4374357e-15, 1.2717259e-15, -7.719794e-17),
    19: (0.0, 1.0027595e-04, -1.1493698e-04, 4.1627367e-05, -7.0773961e-06, 5.7547011e-07, -7.7540549e-08, 2.4349107e-08, -2.514292e-09, 3.1898242e-11, -2.5484162e-11, 5.8414116e-12, -9.363933e-14, -3.9077266e-14, 2.183755e-15, 1.6122368e-17, -6.6941192e-19, -8.8299736e-19, 5.9204723e-20),
    20: (0.0, 7.6435554e-05, -2.4226964e-05, 1.310091e-05, -3.2252917e-06, 1.0453779e-06, -1.8544265e-07, 7.6826704e-09, 7.0657226e-10, 3.098857e-10, -4.8593675e-11, -2.5083731e-12, -2.2276873e-13, 1.8416565e-13, -1.3141527e-14, -8.3988939e-17, 5.2053693e-18, 1.2975583e-18, -4.6653616e-21),
}  # fmt: skip


def rows(d3, d9, d18, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.0223, 1.35, (1.92286, 18.9)),  # 1
        (39.0721, 6.07, (1.788, 47.37)),
        (204.5322, d3, None),
        (65.2302, 1.0, (1.72916, 54.68)),
        (11.1532, 7.0, None),  # 5
        (-70.3404, 1.19, (1.58313, 59.38)),
        (31.2545, 0.1, None),
        (29.4377, 2.3, (1.92286, 20.88)),
        (132.1819, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (20.9666, 2.8, (1.8061, 40.73)),
        (-164.4536, 0.41, None),
        (-49.0804, 0.7, (1.68893, 31.07)),
        (17.4917, 4.01, (1.497, 81.54)),
        (-17.4917, 2.3, None),  # 15
        (-28.0681, 2.2, (2.001, 29.13)),
        (-16.6319, 0.71, (1.58144, 40.75)),
        (43.8333, d18, None),
        (29.6387, 3.85, (1.6935, 53.2)),
        (-28.9486, 3.8, None),  # 20
        (-105.6997, 0.8, (1.85026, 32.27)),
        (18.0034, 2.85, (1.51823, 58.9)),
        (52.5001, d23, None),
        (68.4813, 3.7, (1.7495, 35.28)),
        (-142.424, 11.77, None),  # 25
        (0.0, 2.85, (1.5168, 64.2)),
        (0.0, 2.53, None),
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
