"""US9810889B2/example-2: zoom lens, 14 elements, 17.67 to 50.91 mm, f/2.89 to 4.34. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d18, d23
    1: (17.67, 2.89, 0.6, 14.45, 3.83, 3.3),
    2: (30.0, 3.57, 12.5, 6.73, 2.1, 13.06),
    3: (50.91, 4.34, 26.42, 1.39, 1.53, 23.37),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (0.0, 3.1209698e-04, -4.6940536e-04, 9.9178978e-05, -9.2490073e-06, -1.0800706e-07, 4.0985105e-08, 2.8252612e-09, -3.1958806e-11, -1.5065868e-11, -1.6675742e-12, -6.2441073e-14, -3.9399541e-15, -3.8066176e-16, 1.3843763e-17, -1.0673607e-17, 4.7120238e-18, 4.1399422e-19, -6.0649421e-20),
    7: (0.0, -3.0186656e-05, -2.9760618e-04, 4.6201075e-05, -1.346341e-06, -6.0278728e-07, 4.5811363e-09, 7.4720397e-09, 5.7903094e-10, -1.853221e-11, -9.4180486e-12, -1.0567126e-12, -1.2568924e-14, 9.9189344e-15, 1.6916768e-15, 8.2930896e-17, -1.5311859e-17, -2.4938147e-18, 1.9236998e-19),
    11: (0.0, 6.9448914e-05, -9.9680354e-05, 4.799955e-05, -7.4772477e-06, -1.984806e-06, 8.8879727e-07, -9.8765654e-08, 3.5023912e-09, -9.8501302e-10, -3.1131419e-12, 2.4900325e-11, 3.5380198e-12, -2.5044904e-13, -5.0462625e-14, -1.1694978e-14, -4.3852946e-16, 4.5807825e-16, -2.4150453e-17),
    12: (0.0, 1.7482541e-04, -2.538432e-05, -2.9414438e-05, 2.7157195e-05, -6.0821019e-06, 2.2859211e-07, -1.7457516e-09, 2.1243644e-08, -3.8251259e-10, -5.1671466e-10, -7.7813389e-11, 7.442341e-12, 6.1476856e-12, -8.0024188e-13, -1.281927e-14, -1.4374357e-15, 1.2717259e-15, -7.719794e-17),
    19: (0.0, 1.0391979e-04, -1.2203179e-04, 4.202528e-05, -7.0519796e-06, 5.7449479e-07, -7.7607777e-08, 2.4346968e-08, -2.5143428e-09, 3.1897219e-11, -2.548418e-11, 5.8414113e-12, -9.3639335e-14, -3.9077267e-14, 2.183755e-15, 1.6122368e-17, -6.6941192e-19, -8.8299736e-19, 5.9204723e-20),
    20: (0.0, 8.6515925e-05, -2.651167e-05, 1.3788085e-05, -3.2448478e-06, 1.0458471e-06, -1.853919e-07, 7.6845268e-09, 7.0662041e-10, 3.0988674e-10, -4.8593655e-11, -2.5083728e-12, -2.2276872e-13, 1.8416565e-13, -1.3141527e-14, -8.3988939e-17, 5.2053693e-18, 1.2975583e-18, -4.6653616e-21),
}  # fmt: skip


def rows(d3, d9, d18, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.8952, 1.36, (1.84666, 23.78)),  # 1
        (34.9997, 6.0, (1.883, 40.76)),
        (138.2593, d3, None),
        (48.292, 1.0, (1.755, 52.32)),
        (11.1007, 7.0, None),  # 5
        (-76.614, 1.21, (1.62263, 58.16)),
        (33.5305, 0.21, None),
        (33.418, 2.2, (1.92286, 20.88)),
        (262.4996, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (20.8021, 2.8, (1.8061, 40.73)),
        (-245.8073, 0.35, None),
        (-65.9959, 0.7, (1.6727, 32.1)),
        (17.3921, 4.01, (1.497, 81.54)),
        (-17.3921, 2.3, None),  # 15
        (-23.7268, 2.2, (1.90366, 31.32)),
        (-13.0956, 0.71, (1.60342, 38.03)),
        (38.0005, d18, None),
        (27.8897, 4.0, (1.6935, 53.2)),
        (-27.0941, 3.8, None),  # 20
        (-102.4322, 0.8, (1.85026, 32.27)),
        (18.3339, 2.76, (1.51823, 58.9)),
        (52.5015, d23, None),
        (70.3669, 3.7, (1.7552, 27.51)),
        (-137.0292, 11.77, None),  # 25
        (0.0, 2.85, (1.5168, 64.2)),
        (0.0, 2.31, None),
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
