"""US11300764B2/example-1: zoom lens, 16 elements, 16.504 to 77.783 mm, f/4.12 to 4.13. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d21, d24
    1: (16.504, 4.12, 0.8, 19.488, 2.496, 3.861),
    2: (36.548, 4.13, 14.741, 6.274, 3.84, 17.125),
    3: (77.783, 4.13, 35.652, 1.188, 2.495, 31.386),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    6: (0.0, -2.0156062e-05, 3.1332925e-06, 1.0876565e-07, -1.7774067e-08, -2.0072742e-11, 3.3457813e-11, -3.6041271e-13),
    7: (0.0, -5.1708119e-05, 3.8228839e-06, -1.1063845e-08, -2.4210034e-08, 3.3662549e-09, -3.8954053e-11, -1.1521318e-11),
    15: (0.0, -3.7833014e-05, 8.9432918e-06, -1.8848688e-06, 8.0755296e-08, 1.2507349e-08, -1.2306669e-09, -1.3124899e-11),
    16: (0.0, -2.8854059e-05, 1.2730218e-05, -3.2220609e-06, 2.5722342e-07, 1.3197679e-08, -3.4051477e-09, 1.2147994e-10),
    20: (0.0, -3.8001832e-05, -1.4671735e-05, 8.9777112e-06, -2.5684771e-06, 3.9432287e-07, -3.151878e-08, 1.0102143e-09),
    21: (0.0, 3.2816072e-05, -1.2839953e-05, 7.3318923e-06, -1.9257261e-06, 2.7375207e-07, -2.0706246e-08, 6.3878265e-10),
    28: (0.0, 9.9652891e-06, 5.3568193e-06, -5.3160786e-07, 1.2498677e-08, 1.8271499e-09, -1.769572e-10, 4.9789359e-12),
    29: (0.0, 3.7008339e-05, -1.8060076e-06, 2.4328182e-07, -1.2493449e-09, -1.5154824e-09, 6.3461976e-11, -2.0584295e-15),
}  # fmt: skip


def rows(d5, d13, d21, d24):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (147.65954, 1.5, (1.84666, 23.78)),  # 1
        (66.26836, 5.47, (1.75976, 52.02)),
        (413.58552, 0.15, None),
        (61.13525, 4.83, (1.74437, 53.56)),
        (210.90455, d5, None),  # 5
        (293.87219, 1.5, (1.80998, 40.95)),
        (13.80754, 8.421, None),
        (-17.04404, 0.7, (1.66656, 56.91)),
        (-55.15886, 0.705, None),
        (117.74408, 3.699, (1.94595, 17.98)),  # 10
        (-39.74485, 1.406, None),
        (-20.28011, 0.7, (1.847, 22.65)),
        (-30.35505, d13, None),
        (0.0, 0.5, None),  # 14: stop
        (19.72898, 4.886, (1.68948, 31.02)),  # 15
        (-228.86837, 2.415, None),
        (35.75828, 0.7, (1.85896, 22.73)),
        (11.37584, 3.606, (1.618, 63.33)),
        (19.94929, 1.6, None),
        (17.11541, 5.718, (1.497, 81.61)),  # 20
        (-22.47607, d21, None),
        (78.01772, 2.0, (1.85896, 22.73)),
        (-105.36171, 0.61, (1.8044, 39.59)),
        (20.27468, d24, None),
        (119.51326, 3.106, (1.61807, 47.62)),  # 25
        (-75.27031, 1.3, (1.81996, 46.01)),
        (120.384, 0.933, None),
        (-109.16204, 3.553, (1.58313, 59.38)),
        (-31.21099, 14.685, None),
        (0.0, 2.85, (1.5168, 64.2)),  # 30
        (0.0, 1.0, None),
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
