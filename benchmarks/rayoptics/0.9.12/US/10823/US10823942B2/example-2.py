"""US10823942B2/example-2: zoom lens, 23 elements, 72.099 to 193.994 mm, f/2.88 to 2.84. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, d6, d10, d17, d22, d30, d32, d42
    1: (72.0993, 2.8843, 11.4673, 2.0, 27.321, 15.6014, 7.5889, 4.6665, 26.156377),
    2: (117.4982, 2.8234, 13.5172, 20.4322, 19.1976, 3.2427, 5.4002, 6.8552, 26.124902),
    3: (193.9939, 2.841, 16.6344, 30.6287, 2.0, 7.1266, 2.5, 9.7555, 26.0724),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    26: (0.0, -2.82016e-06, 3.29888e-10, 0.0, 0.0),
    31: (0.0, 1.31109e-06, -1.21377e-08, 1.60767e-11, 0.0),
    32: (0.0, -5.89265e-06, -1.37586e-08, -3.25364e-11, 5.6761e-14),
    33: (0.0, -8.03408e-07, 5.54118e-09, -1.98714e-11, 2.94441e-14),
}  # fmt: skip


def rows(d6, d10, d17, d22, d30, d32, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (472.3226, 3.0, (1.6584, 50.8546)),  # 1
        (141.7936, 1.5, None),
        (190.9826, 8.0, (1.437, 95.1004)),
        (-240.2622, 0.4, None),
        (63.691, 8.5, (1.437, 95.1004)),  # 5
        (195.8736, d6, None),
        (61.6913, 2.6, (1.7408, 27.7605)),
        (43.8132, 0.7, None),
        (45.7874, 9.0, (1.5935, 67.0018)),
        (173.394, d10, None),  # 10
        (-358.4322, 1.5, (1.8042, 46.5025)),
        (37.5458, 6.2163, None),
        (-129.5938, 1.5, (1.7292, 54.6735)),
        (33.8694, 7.8792, (1.8467, 23.7848)),
        (-158.0603, 3.1441, None),  # 15
        (-54.4633, 1.5, (1.9037, 31.315)),
        (-206.0295, d17, None),
        (175.3369, 2.8, (1.8348, 42.7218)),
        (-227.8575, 0.2, None),
        (112.5478, 7.4312, (1.497, 81.6084)),  # 20
        (-40.6534, 1.8, (1.8061, 33.2694)),
        (-112.0471, d22, None),
        (0.0, 2.0, None),  # 23: stop
        (41.5211, 4.5, (1.497, 81.6084)),
        (194.6215, 0.2, None),  # 25
        (65.3312, 4.5, (1.6935, 53.2008)),
        (-271.1528, 0.2, None),
        (115.4542, 1.5, (1.9108, 35.25)),
        (24.1479, 8.0, (1.5481, 45.8207)),
        (-161.4412, d30, None),  # 30
        (261.4705, 1.2, (1.592, 67.0227)),
        (24.8412, d32, None),
        (34.9196, 6.0, (1.5935, 67.0018)),
        (907.0752, 1.3, (1.8052, 25.4564)),
        (187.3866, 3.2933, None),  # 35
        (38.4955, 3.0, (1.6385, 55.4496)),
        (58.9708, 3.1071, None),
        (-128.0509, 1.6, (1.7292, 54.6735)),
        (23.6324, 10.0, (1.62, 36.3006)),
        (-60.7297, 1.0237, None),  # 40
        (-41.9722, 1.3, (1.8348, 42.7218)),
        (922.4511, d42, None),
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
