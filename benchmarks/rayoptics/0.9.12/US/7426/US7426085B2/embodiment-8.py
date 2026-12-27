"""US7426085B2/embodiment-8: zoom lens, 12 elements, 5.6 to 55.87 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d13, d19, d21, d26; F/4 is assumed, no result depends on it
    1: (5.6, 4.0, 0.6, 22.958, 6.87, 9.243, 1.091207),
    2: (17.78, 4.0, 10.177, 9.039, 11.57, 18.463, 1.077287),
    3: (55.87, 4.0, 19.495, 2.1, 21.064, 15.907, 1.114021),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 2.94613e-04, 3.42754e-06, -1.36154e-07, 7.20999e-09),
    15: (0.0, -7.97329e-05, 6.33797e-08, -1.42916e-08, 1.27635e-10),
    20: (0.0, -5.27869e-05, 8.63176e-08, 1.15686e-09, -2.44882e-10),
}  # fmt: skip


def rows(d5, d13, d19, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.649, 1.0, (1.84666, 23.78)),  # 1
        (24.155, 4.6, (1.497, 81.61)),
        (0.0, 0.15, None),
        (27.312, 2.9, (1.7725, 49.65)),
        (84.456, d5, None),  # 5
        (84.456, 0.65, (1.834, 37.35)),
        (5.848, 2.608, None),
        (0.0, 9.0, (1.62299, 58.11)),
        (0.0, 0.324, None),
        (-21.301, 0.72, (1.66547, 55.18)),  # 10
        (17.419, 0.485, None),
        (36.744, 2.0, (1.84666, 23.78)),
        (-23.72, d13, None),  # 13: stop
        (0.0, 1.8, None),
        (11.496, 2.0, (1.74993, 45.37)),  # 15
        (-73.174, 3.262, None),
        (11.831, 1.8, (1.6516, 58.44)),
        (-26.925, 0.6, (1.80518, 25.46)),
        (7.009, d19, None),
        (11.933, 1.8, (1.5145, 63.05)),  # 20
        (31.454, d21, None),
        (13.241, 2.15, (1.6968, 55.48)),
        (-13.241, 0.6, (1.7552, 27.52)),
        (-40.391, 0.5, None),
        (0.0, 0.9, (1.5168, 64.2)),  # 25
        (0.0, d26, None),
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
