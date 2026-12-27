"""US11300764B2/example-5: zoom lens, 16 elements, 16.494 to 77.736 mm, f/4.12 to 4.13. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d21, d24
    1: (16.494, 4.12, 0.8, 19.916, 2.494, 3.953),
    2: (36.526, 4.13, 12.774, 6.256, 3.934, 18.598),
    3: (77.736, 4.13, 34.757, 1.433, 2.492, 32.685),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    6: (0.0, -2.3655363e-05, 2.8434972e-06, 1.2915494e-07, -1.5994964e-08, -1.1375601e-10, 2.9945832e-11, -1.9862184e-13),
    7: (0.0, -5.3728186e-05, 3.8702629e-06, -1.1307658e-07, -1.5080856e-08, 3.5036777e-09, -1.210717e-10, -6.5028915e-12),
    15: (0.0, -3.4165966e-05, 9.0520891e-06, -1.7407849e-06, 6.7458682e-08, 1.2063751e-08, -1.1489145e-09, -6.5171513e-12),
    16: (0.0, -2.5732809e-05, 1.4563115e-05, -3.3956346e-06, 2.5664612e-07, 1.4397885e-08, -3.3702215e-09, 1.1861303e-10),
    20: (0.0, -4.4280271e-05, -1.5653598e-05, 9.054075e-06, -2.5669171e-06, 3.9472318e-07, -3.1668403e-08, 1.0098062e-09),
    21: (0.0, 4.4114101e-05, -1.5431545e-05, 7.745906e-06, -1.940548e-06, 2.7266272e-07, -2.0784346e-08, 6.4383577e-10),
    28: (0.0, 9.3389749e-06, 6.7261449e-06, -6.0563648e-07, 1.19663e-08, 1.6794483e-09, -1.5723829e-10, 4.7559789e-12),
    29: (0.0, 4.0215836e-05, -8.4851556e-07, 1.9487091e-07, -3.1052206e-10, -1.8555477e-09, 8.6125504e-11, -1.2615438e-13),
}  # fmt: skip


def rows(d5, d13, d21, d24):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (276.64953, 1.5, (2.1042, 17.02)),  # 1
        (106.1986, 4.552, (1.8919, 37.13)),
        (-1677.82377, 0.15, None),
        (56.3314, 4.817, (1.7725, 49.6)),
        (155.87618, d5, None),  # 5
        (149.55316, 1.5, (1.80998, 40.95)),
        (13.57868, 8.395, None),
        (-17.68901, 0.7, (1.703, 52.38)),
        (-54.91943, 0.875, None),
        (105.03887, 3.591, (1.94595, 17.98)),  # 10
        (-46.32614, 1.558, None),
        (-20.64389, 0.7, (1.7888, 28.43)),
        (-30.18069, d13, None),
        (0.0, 0.5, None),  # 14: stop
        (19.33407, 5.075, (1.68948, 31.02)),  # 15
        (-182.20393, 1.728, None),
        (41.69835, 0.7, (1.7783, 23.91)),
        (10.65894, 4.233, (1.5941, 60.47)),
        (20.25219, 1.6, None),
        (16.23382, 6.0, (1.43875, 94.66)),  # 20
        (-20.10236, d21, None),
        (77.20179, 2.0, (1.85896, 22.73)),
        (-120.80822, 0.61, (1.8044, 39.59)),
        (19.9695, d24, None),
        (198.83439, 3.01, (1.95375, 32.32)),  # 25
        (-77.70704, 1.3, (2.001, 29.14)),
        (173.84906, 1.124, None),
        (-63.2984, 3.294, (1.58313, 59.38)),
        (-27.70698, 14.724, None),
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
