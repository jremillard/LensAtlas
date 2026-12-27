"""USRE39899E/example-9: zoom lens, 9 elements, 3.281 to 9.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d3, d8, d9, d14, d16; F/4 is assumed, no result depends on it
    1: (3.281, 4.0, 0.5, 6.03, 3.91, 0.64, 2.983934),
    2: (5.633, 4.0, 3.55, 2.99, 2.44, 1.59, 3.500311),
    3: (9.5, 4.0, 5.78, 0.75, 0.68, 2.27, 4.598175),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -6.74025e-04, -3.39527e-05, 6.1749e-06, -3.69154e-07),
    15: (0.0, -1.22978e-03, 2.57259e-04, -5.94053e-05, 5.10256e-05),
}  # fmt: skip


def rows(d3, d8, d9, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (13.782, 0.9, (1.84666, 23.78)),  # 1
        (11.125, 2.64, (1.6968, 55.53)),
        (73.145, d3, None),
        (16.578, 0.6, (1.84666, 23.78)),
        (3.821, 2.97, None),  # 5
        (-16.432, 0.47, (1.58913, 61.14)),
        (4.721, 2.5, (1.84666, 23.78)),
        (36.357, d8, None),
        (0.0, d9, None),  # 9: stop
        (6.997, 2.32, (1.58913, 61.3)),  # 10
        (-13.157, 0.1, None),
        (5.948, 2.5, (1.7725, 49.6)),
        (-9.882, 0.45, (1.80518, 25.42)),
        (3.525, d14, None),
        (6.328, 2.5, (1.58913, 61.3)),  # 15
        (-18.262, d16, None),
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
