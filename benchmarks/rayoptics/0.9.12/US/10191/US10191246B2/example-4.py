"""US10191246B2/example-4: zoom lens, 16 elements, 32.48 to 61.38 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d3, d11, d21, d25, d30
    1: (32.48, 4.12, 0.93, 13.92, 2.54, 0.78, 0.001197),
    2: (44.65, 4.12, 8.19, 6.69, 3.93, 10.2, 0.010965),
    3: (61.38, 4.12, 22.13, 1.74, 5.21, 18.22, 0.012524),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    6: (-0.35460582, 8.2750662e-07, -2.7628065e-06, 5.9497197e-07, -5.6619233e-08, 1.5840542e-09, -9.529874e-11, 4.2401502e-11, -4.7113217e-12, 2.434126e-13, -1.3677695e-14, 1.1167957e-15, -5.2543704e-17, 9.1198339e-19),
    15: (-0.02332174, -3.4782793e-05, -4.1537029e-06, 8.5295259e-07, 2.7888695e-10, -1.2403035e-08, 4.0014214e-10, 1.4793228e-10, -1.2754981e-11, 1.2188827e-12, -3.997539e-13, 5.4532462e-14, -3.1313559e-15, 6.6246435e-17),
    16: (-6.0, 3.3854972e-06, -4.0878035e-06, 6.6519487e-07, 1.2864216e-07, -3.6298908e-08, 2.1717695e-09, 1.4678175e-10, -7.6662866e-12, -1.6233415e-12, -8.0225976e-14, 3.9969179e-14, -2.9108379e-15, 6.7292978e-17),
    22: (-4.3268958, 1.7800912e-05, -1.4430158e-06, 5.6226588e-08, 1.3784442e-08, 3.0768746e-09, -7.6978364e-10, -7.267381e-12, 1.2832766e-11, -1.1026885e-12, 1.0480622e-14, 3.252374e-15, -1.8409916e-16, 3.2403356e-18),
    23: (-1.012814093, 2.4799881e-05, -2.7038149e-06, 2.4416181e-07, 4.6405261e-08, -1.5401534e-08, 2.3901995e-09, -2.0988432e-10, 2.1998336e-12, 2.0503039e-12, -2.9284393e-13, 2.1185963e-14, -8.3430553e-16, 1.3952332e-17),
}  # fmt: skip


def rows(d3, d11, d21, d25, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (76.5341, 1.72, (1.80809, 22.76)),  # 1
        (50.928, 7.9528, (1.83481, 42.72)),
        (165.3252, d3, None),
        (103.8469, 1.35, (1.90366, 31.31)),
        (20.8556, 0.49, (1.63351, 23.63)),  # 5
        (18.8215, 11.6449, None),
        (-132.1313, 1.3242, (1.53775, 74.7)),
        (31.4734, 5.6787, (1.92119, 23.96)),
        (-782.1518, 8.0123, None),
        (-38.7789, 1.1991, (1.6935, 53.2)),  # 10
        (-93.0078, d11, None),
        (22.296, 5.9513, (1.43875, 94.66)),
        (-48.0796, 1.899, None),
        (0.0, 3.8521, None),  # 14: stop
        (-235.6937, 1.9499, (1.6935, 53.18)),  # 15
        (320.7407, 2.6473, None),
        (0.0, 1.2991, (1.66998, 39.27)),
        (49.7098, 3.4493, None),
        (47.1351, 1.4091, (1.54814, 45.82)),
        (24.6086, 8.077, (1.497, 81.54)),  # 20
        (-20.7419, d21, None),
        (107.1909, 3.9178, (1.68893, 31.16)),
        (45.2777, 12.482, None),
        (-16.8941, 1.1992, (1.80518, 25.46)),
        (-24.2338, d25, None),  # 25
        (-75.6856, 6.5851, (1.90366, 31.31)),
        (-34.4124, 1.5191, (1.60342, 38.01)),
        (-50.3641, 26.2395, None),
        (0.0, 3.25, (1.5168, 64.2)),
        (0.0, d30, None),  # 30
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
