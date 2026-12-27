"""US7126762B2/example-1: zoom lens, 9 elements, 6.34 to 36.82 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17, d19; F/4 is assumed, no result depends on it
    1: (6.34, 4.0, 0.7, 19.619, 5.149, 4.025, 1.104066),
    2: (15.49, 4.0, 11.151, 7.391, 8.458, 5.366, 1.099404),
    3: (36.82, 4.0, 18.059, 1.3, 19.026, 3.906, 1.090618),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.4719e-04, 1.76015e-05, -2.59332e-07, 1.2308e-09),
    7: (0.0, -5.11326e-04, 1.95818e-05, -2.67476e-07, 2.15864e-10),
    13: (0.0, -7.06626e-04, -2.2576e-05, -9.09153e-07, 4.13444e-08),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.591, 0.8, (1.84666, 23.78)),  # 1
        (19.732, 2.7, (1.7725, 49.65)),
        (186.014, d3, None),
        (30.265, 1.0, (1.8061, 33.27)),
        (7.881, 2.935, None),  # 5
        (-98.093, 1.1, (1.66547, 55.18)),
        (8.517, 0.72, None),
        (10.136, 2.0, (1.84666, 23.78)),
        (51.123, d9, None),  # 9: stop
        (0.0, 0.81, None),  # 10
        (6.485, 1.62, (1.6968, 55.48)),
        (452.791, 1.046, None),
        (9.073, 1.71, (1.66547, 55.18)),
        (-203.752, 0.63, (1.80518, 25.46)),
        (4.878, d15, None),  # 15
        (10.677, 1.935, (1.7433, 49.23)),
        (89.181, d17, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d19, None),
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
