"""US10955644B2/example-6: zoom lens, 22 elements, 140.63 to 360.31 mm, f/4.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d10, d26, d29, d32
    1: (140.63, 4.21, 4.27, 66.32, 13.96, 14.81, 7.29),
    2: (220.6, 4.21, 37.72, 32.87, 12.73, 14.99, 8.34),
    3: (360.31, 4.21, 69.09, 1.5, 3.0, 23.0, 10.06),
}

ASPHERES = {  # surface: K, A4, A6, A8
    25: (0.0, -1.09321e-05, -6.77521e-09, -9.79193e-12),
    26: (0.0, 3.46924e-06, -6.11169e-09, 2.50249e-12),
}  # fmt: skip


def rows(d5, d10, d26, d29, d32):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (133.168, 11.81, (1.48749, 70.23)),  # 1
        (-2359.129, 0.2, None),
        (116.357, 3.8, (1.834, 37.16)),
        (70.858, 15.07, (1.43875, 94.66)),
        (899.129, d5, None),  # 5
        (-1781.962, 2.35, (1.48749, 70.23)),
        (46.329, 5.97, (1.85478, 24.8)),
        (66.914, 5.15, None),
        (-187.736, 1.8, (1.6968, 55.53)),
        (151.953, d10, None),  # 10
        (54.375, 7.87, (1.70154, 41.24)),
        (-528.893, 0.55, None),
        (36.389, 8.56, (1.497, 81.54)),
        (-187.152, 1.8, (1.883, 40.76)),
        (152.853, 4.91, None),  # 15
        (0.0, 2.6, None),  # 16: stop
        (96.92, 1.51, (2.001, 29.13)),
        (23.355, 7.03, (1.497, 81.54)),
        (165.16, 7.35, None),
        (-279.36, 3.4, (1.801, 34.97)),  # 20
        (-35.122, 1.0, (1.6968, 55.53)),
        (87.557, 1.41, None),
        (-386.52, 1.0, (1.788, 47.37)),
        (70.056, 3.5, None),
        (25.776, 6.84, (1.61881, 63.85)),  # 25
        (-57.485, d26, None),
        (68.637, 1.0, (1.83481, 42.73)),
        (16.711, 2.1, (1.8081, 22.76)),
        (22.025, d29, None),
        (-135.932, 2.4, (1.76182, 26.52)),  # 30
        (-16.289, 1.0, (1.883, 40.76)),
        (39.756, d32, None),
        (53.677, 5.0, (1.84666, 23.78)),
        (-31.22, 0.2, None),
        (-65.245, 4.5, (1.8, 29.84)),  # 35
        (-17.459, 1.5, (1.94595, 17.98)),
        (-109.637, 25.79, None),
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
