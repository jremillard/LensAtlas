"""US20060007559A1/example-4: zoom lens, 8 elements, 18.5 to 53.5 mm, f/3.56 to 5.9. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d5, d14
    1: (18.5, 3.56, 44.09357, 41.8429),
    2: (35, None, 13.18951, 62.0096),
    3: (53.5, 5.9, 1.20774, 84.6208),
}

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-0.9625, 7.9879e-06, 3.0368e-06, 0.0, -2.1516e-08, 0.0, 5.2594e-11, 0.0, -2.5891e-13),
}  # fmt: skip


def rows(d5, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (181.0591, 2.0, (1.7725, 49.61)),  # 1
        (17.2, 0.2, (1.55389, 38.09)),
        (12.763, 12.25, None),
        (33.8814, 2.8, (1.86074, 23.06)),
        (65.8125, d5, None),  # 5
        (42.5378, 2.6, (1.497, 81.61)),
        (-94.5446, 1.8, None),
        (0.0, 2.0, None),  # 8: stop
        (24.2385, 4.0, (1.5168, 64.1)),
        (-35.8523, 0.8, (1.7725, 49.61)),  # 10
        (67.243, 11.2, None),
        (54.1555, 0.8, (1.834, 37.17)),
        (15.5723, 4.5, (1.5168, 64.1)),
        (-35.4635, d14, None),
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


# Where the F-number is not given, 4 is used. No result depends on it.
out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / (f_number or 4))
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
