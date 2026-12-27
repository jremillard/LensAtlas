"""USRE39899E/example-3: zoom lens, 8 elements, 3.238 to 9.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d3, d7, d8, d14, d16; F/4 is assumed, no result depends on it
    1: (3.238, 4.0, 0.68, 4.85, 3.32, 1.22, 3.045558),
    2: (5.605, 4.0, 3.22, 2.31, 2.13, 2.01, 3.440058),
    3: (9.3, 4.0, 4.76, 0.76, 0.55, 2.63, 4.405933),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -2.85671e-03, -5.00585e-06, 0.0, 1.15287e-06),
    9: (-0.218, -2.5305e-03, -3.22409e-05, 1.054e-05, -1.24302e-06),
    15: (0.0, -1.11182e-03, 2.52212e-04, -6.19443e-05, 1.11194e-05),
}  # fmt: skip


def rows(d3, d7, d8, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (11.229, 0.71, (1.84666, 23.78)),  # 1
        (8.678, 1.82, (1.60311, 60.64)),
        (-4524.933, d3, None),
        (-44.964, 0.49, (1.7725, 49.6)),
        (2.859, 1.07, None),  # 5
        (10.754, 1.04, (1.80518, 25.42)),
        (0.0, d7, None),
        (0.0, d8, None),  # 8: stop
        (4.318, 1.55, (1.58913, 61.18)),
        (-13.012, 0.09, None),  # 10
        (4.72, 1.16, (1.72916, 54.68)),
        (30.878, 0.09, None),
        (8.26, 0.41, (1.84666, 23.78)),
        (2.4, d14, None),
        (5.989, 1.03, (1.58913, 61.14)),  # 15
        (666.49, d16, None),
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
