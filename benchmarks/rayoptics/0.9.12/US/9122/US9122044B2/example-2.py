"""US9122044B2/example-2: zoom lens, 12 elements, 18.57 to 53.49 mm, f/3.9 to 5.35. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d17, d22, d24
    1: (18.57, 3.9, 1.25, 13.07, 6.32, 14.0, 3.701847),
    2: (31.52, 4.57, 13.59, 6.27, 5.67, 21.94, 3.699716),
    3: (53.49, 5.35, 26.09, 1.5, 6.2, 30.5, 3.705584),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (0.0, 7.7294095e-04, -8.256403e-04, 1.5972175e-04, -1.3654064e-05, -1.3147131e-08, 5.1131495e-08, 2.8424922e-09, -7.9589785e-11, -1.9129804e-11, -1.6404664e-12, -3.0627354e-14, -3.9737941e-15, -9.1532184e-16, -7.3953235e-17, -1.5155446e-17, 5.7751296e-18, 6.8530249e-19, -6.4107984e-20),
    7: (0.0, 4.5925205e-04, -6.4596398e-04, 1.0110441e-04, -3.5237294e-06, -7.2951097e-07, 9.8415985e-09, 8.6622861e-09, 6.6114284e-10, -2.5366154e-11, -1.1309807e-11, -1.2151014e-12, -1.1577556e-14, 1.2276725e-14, 2.0033109e-15, 1.029047e-16, -1.7088399e-17, -3.0811222e-18, 2.232018e-19),
    11: (0.0, 5.1822713e-05, -1.7928966e-05, 5.0025256e-05, -8.136515e-06, -1.8257291e-06, 9.2380447e-07, -1.031827e-07, 2.4485261e-09, -9.8842555e-10, 1.3106614e-11, 3.1547325e-11, 3.7271694e-12, -3.3313081e-13, -7.5200539e-14, -1.5656797e-14, 1.801004e-16, 6.1160991e-16, -4.2102553e-17),
    12: (0.0, 1.0543595e-04, 1.4953608e-04, -3.1341644e-05, 2.6620034e-05, -5.7862017e-06, 2.7147304e-07, -7.6528715e-09, 1.9686884e-08, -3.2779039e-10, -4.9803502e-10, -7.1983315e-11, 7.3771456e-12, 6.0592732e-12, -8.0935524e-13, -1.6013761e-14, -1.1186185e-15, 1.3728031e-15, -8.4223117e-17),
    18: (0.0, 2.990445e-04, -1.6447355e-04, 4.7685221e-05, -7.1990642e-06, 4.7821369e-07, -7.0083687e-08, 2.4434743e-08, -2.5285971e-09, 3.1135956e-11, -2.5915804e-11, 5.8328269e-12, -9.3790369e-14, -3.8333527e-14, 2.2304854e-15, 2.012985e-17, -1.9021524e-18, -9.8623991e-19, 7.1041251e-20),
    19: (0.0, 3.7579612e-04, -1.2858181e-04, 3.2353339e-05, -5.5731177e-06, 1.1541917e-06, -1.8751492e-07, 7.4584887e-09, 7.6904217e-10, 3.0514843e-10, -4.847691e-11, -2.506009e-12, -2.2604863e-13, 1.8385382e-13, -1.3189289e-14, -7.9987896e-17, 6.7535924e-18, 1.4541716e-18, -3.2721937e-20),
}  # fmt: skip


def rows(d3, d9, d17, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (57.744, 1.36, (1.92286, 18.9)),  # 1
        (37.8187, 6.58, (1.83481, 42.73)),
        (296.5015, d3, None),
        (124.9944, 1.0, (1.61605, 44.22)),
        (10.3118, 6.3, None),  # 5
        (-214748.3648, 1.05, (1.69098, 52.95)),
        (17.9662, 0.78, None),
        (17.845, 2.2, (1.92286, 18.9)),
        (37.0587, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (15.9066, 2.8, (1.80348, 40.44)),
        (-214748.3648, 1.26, None),
        (-45.9992, 0.71, (1.6727, 32.1)),
        (13.6486, 4.0, (1.497, 81.54)),
        (-11.8787, 3.81, None),  # 15
        (-60.6858, 0.7, (1.7725, 49.6)),
        (37.9994, d17, None),
        (26.1687, 4.0, (1.69098, 52.95)),
        (-37.472, 1.0, None),
        (-37.2319, 0.81, (1.86985, 41.02)),  # 20
        (28.1637, 2.91, (1.51999, 51.35)),
        (-55.202, d22, None),
        (0.0, 2.85, (1.5168, 64.2)),
        (0.0, d24, None),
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
