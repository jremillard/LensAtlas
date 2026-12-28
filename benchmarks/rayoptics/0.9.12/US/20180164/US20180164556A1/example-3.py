"""US20180164556A1/example-3: zoom lens, 17 elements, 11.29 to 17.62 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, d12, d17, d21, d29
    1: (11.29, 2.8, 14.885, 3.792, 6.037, 36.7179),
    2: (14.03, 2.8, 7.647, 6.807, 3.691, 40.8518),
    3: (17.62, 2.8, 1.664, 9.087, 0.989, 47.3763),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    4: (-1.0, 1.12e-05, -4.885e-08, 2.045e-10, -1.364e-12, 1.438e-15),
    23: (0.0, 3.473e-05, -3.918e-07, 3.588e-09, -1.068e-11, 0.0),
    24: (0.0, 2.382e-06, -3.54e-07, 3.245e-09, -8.728e-12, 0.0),
}


def rows(d12, d17, d21, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.207, 1.91, (1.65, 60.2)),  # 1
        (25.298, 0.18, None),
        (24.406, 3.0, (1.52538, 56.3)),
        (12.814, 6.776, None),
        (24.325, 1.7, (1.816, 46.6)),  # 5
        (14.951, 8.395, None),
        (-34.415, 1.381, (1.80999, 46.5)),
        (19.117, 4.771, (1.56247, 42.2)),
        (196.04, 0.5, None),
        (31.675, 9.174, (1.54, 48.5)),  # 10
        (-16.348, 1.449, (1.804, 46.6)),
        (-34.521, d12, None),
        (36.312, 1.404, (1.85, 25.1)),
        (18.782, 4.781, (1.61702, 36.3)),
        (-71.849, 4.8, None),  # 15
        (76.485, 2.58, (1.60342, 38)),
        (-122.375, d17, None),
        (0.0, 2.873, None),  # 18: stop
        (-35.565, 1.22, (1.804, 46.6)),
        (19.977, 3.359, (1.84666, 23.8)),  # 20
        (91.242, d21, None),
        (25.941, 6.207, (1.497, 81.6)),
        (-27.244, 0.25, None),
        (-95.569, 0.2, (1.52972, 42.7)),
        (-91.464, 1.2, (1.9165, 31.6)),  # 25
        (19.827, 6.652, (1.497, 81.6)),
        (-78.444, 0.15, None),
        (73.631, 6.975, (1.497, 81.6)),
        (-27.186, d29, None),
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
