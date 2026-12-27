"""US7433132B2/example-11: zoom lens, 9 elements, 6.62 to 44.97 mm, f/3.44 to 5.01. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d3, d8, d14, d16
    1: (6.62, 3.44, 0.3, 12.24, 4.0, 4.84),
    2: (16.87, 4.91, 5.71, 7.9, 12.49, 3.6),
    3: (44.97, 5.01, 11.67, 1.77, 13.1, 2.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-20.755, 1.51899e-05, -2.74484e-08, 3.19103e-11, 1.51082e-13),
    4: (-88.808, 2.72233e-04, -1.0327e-05, 4.99104e-07, -7.03571e-09),
    5: (5.715, 9.76937e-07, -1.52989e-05, 5.01342e-07, -1.25456e-08),
    10: (-3.567, 2.13009e-03, -6.35403e-05, 2.94077e-06, -2.18484e-08),
    11: (10.628, 8.076e-04, 6.73556e-06, 1.75247e-06, 7.93089e-09),
    15: (0.124, 1.29001e-04, 1.04784e-05, -4.85185e-07, 7.93527e-09),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (16.869, 0.8, (1.94595, 17.98)),  # 1
        (13.695, 3.68, (1.59201, 67.07)),
        (-57.815, d3, None),
        (-42.294, 0.7, (1.8061, 40.92)),
        (12.696, 2.08, None),  # 5
        (-11.746, 0.6, (1.883, 40.76)),
        (9.844, 2.01, (1.94595, 17.98)),
        (-13988.729, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (5.454, 2.39, (1.497, 81.54)),  # 10
        (-16.944, 0.1, None),
        (6.94, 2.07, (1.762, 40.1)),
        (-6100.501, 0.41, (1.74, 28.3)),
        (3.605, d14, None),
        (17.114, 2.64, (1.5311, 55.91)),  # 15
        (-19.673, d16, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 1.2, None),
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
