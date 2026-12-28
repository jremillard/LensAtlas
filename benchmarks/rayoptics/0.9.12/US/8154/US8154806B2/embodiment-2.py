"""US8154806B2/embodiment-2: zoom lens, 10 elements, 6.2 to 52.01 mm, f/2.86 to 5.92. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d7, d11, d19, d21, d25
    1: (6.2, 2.86, 0.6, 3.42, 18.45, 5.81, 5.58, 0.14268),
    2: (11.87, 4.24, 3.57, 4.77, 8.99, 15.13, 4.37, 0.145637),
    3: (52.01, 5.92, 19.47, 0.9, 1.07, 27.82, 3.47, 0.100447),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.00147318, -2.76172e-06, 1.65539e-08, -2.04516e-10, 7.68381e-13),
    8: (-6.65199, 5.51647e-05, 3.24022e-06, -1.86697e-07, 3.36903e-09),
    13: (1.49601, -2.91442e-04, -2.01215e-06, -7.61092e-08, 1.12157e-09),
    20: (-23.0773, -2.61671e-05, 4.44146e-06, 6.0986e-08, -6.83702e-09),
}  # fmt: skip


def rows(d3, d7, d11, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.406, 0.1, (1.62524, 25.2)),  # 1
        (19.497, 4.26, (1.8352, 53)),
        (109.277, d3, None),
        (44.993, 0.95, (1.8275, 51.5)),
        (8.74, 4.0, None),  # 5
        (0.0, 11.5, (2.0033, 28.3)),
        (0.0, d7, None),
        (-25.448, 1.35, (1.56732, 42.8)),
        (13.094, 0.41, None),
        (16.345, 1.48, (1.92286, 18.9)),  # 10
        (61.229, d11, None),
        (0.0, 0.65, None),  # 12: stop
        (10.883, 2.09, (1.48749, 70.2)),
        (-31.344, 0.1, None),
        (6.228, 3.17, (1.48749, 70.2)),  # 15
        (11.707, 0.6, (2.0033, 28.3)),
        (5.148, 2.35, None),
        (9.889, 1.26, (1.48749, 70.2)),
        (54.982, d19, None),
        (29.723, 2.08, (1.48749, 70.2)),  # 20
        (-23.965, d21, None),
        (0.0, 0.6, (1.51633, 64.1)),
        (0.0, 0.9, None),
        (0.0, 0.4, (1.51633, 64.1)),
        (0.0, d25, None),  # 25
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
