"""US7301711B2/table-7: zoom lens, 16 elements, 16.48 to 48.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d15, d21, d28; F/4 is assumed, no result depends on it
    1: (16.48, 4.0, 3.1, 22.66, 5.1, 39.007216),
    2: (28.0, 4.0, 18.0, 11.18, 3.21, 50.927938),
    3: (48.5, 4.0, 36.34, 4.1, 2.0, 65.093625),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.0, 1.4926e-05, -2.6934e-08, 4.6606e-11),
    19: (-1.0, -1.0153e-05, -2.6627e-08, 0.0),
    27: (-1.0, -1.19e-05, 1.2828e-08, -4.1448e-11),
    28: (-1.0, 1.1025e-05, 3.3109e-08, -7.9278e-12),
}  # fmt: skip


def rows(d5, d15, d21, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (229.819, 2.4, (1.84666, 23.8)),  # 1: stop
        (86.758, 6.2, (1.713, 53.9)),
        (490.65, 0.2, None),
        (66.686, 5.19, (1.7725, 49.6)),
        (161.314, d5, None),  # 5
        (61.153, 0.1, (1.527, 43.7)),
        (47.58, 1.5, (1.83481, 42.7)),
        (13.634, 7.29, None),
        (-53.077, 1.2, (1.83481, 42.7)),
        (36.117, 0.1, None),  # 10
        (26.693, 6.15, (1.64769, 33.8)),
        (-44.082, 1.49, None),
        (-23.788, 1.22, (1.804, 46.6)),
        (49.598, 3.68, (1.84666, 23.8)),
        (-49.598, d15, None),  # 15
        (48.3, 4.17, (1.497, 81.6)),
        (-147.301, 1.38, None),
        (34.681, 6.39, (1.58636, 60.9)),
        (-88.004, 4.14, None),
        (-23.324, 1.31, (1.834, 37.2)),  # 20
        (552.315, d21, None),
        (37.316, 8.47, (1.497, 81.6)),
        (-37.316, 0.2, None),
        (65.008, 4.86, (1.48749, 70.2)),
        (-65.008, 1.2, (1.80518, 25.4)),  # 25
        (-1420.95, 1.07, None),
        (-1000.0, 2.56, (1.58636, 60.9)),
        (-73.838, d28, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
