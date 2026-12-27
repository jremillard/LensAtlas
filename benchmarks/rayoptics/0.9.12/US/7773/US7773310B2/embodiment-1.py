"""US7773310B2/embodiment-1: zoom lens, 11 elements, 4.814 to 26.89 mm, f/2.55 to 3.32. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d8, d13, d16, d19
    1: (4.814, 2.548, 0.6, 11.393, 5.311, 1.391),
    2: (11.384, 2.62, 6.677, 5.317, 2.949, 3.753),
    3: (26.89, 3.318, 11.093, 0.9, 2.401, 4.301),
}

ASPHERES = {  # surface: K, A4
    7: (0.0, -3.94168e-05),
    8: (0.0, -4.65627e-05),
    15: (0.0, -1.96708e-04),
    16: (0.0, 9.70637e-05),
    17: (0.0, -2.00703e-04),
}  # fmt: skip


def rows(d8, d13, d16, d19):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (200.0, 0.7, (1.92286, 20.88)),  # 1
        (23.127, 1.9136, (1.5168, 64.2)),
        (60.0, 1.1594, None),
        (0.0, 7.52, (1.834, 37.34)),
        (0.0, 7.52, (1.834, 37.34)),  # 5
        (0.0, 0.2, None),
        (14.068, 3.0647, (1.62263, 58.16)),
        (-28.786, d8, None),
        (300.3, 0.45, (1.883, 40.8)),
        (6.921, 1.3297, None),  # 10
        (-7.223, 0.45, (1.83481, 42.72)),
        (8.092, 1.4665, (1.92286, 20.88)),
        (-31.146, d13, None),
        (0.0, 1.2, None),  # 14: stop
        (9.701, 1.75, (1.62263, 58.16)),  # 15
        (-28.15, d16, None),
        (38.584, 2.3178, (1.80139, 45.45)),
        (-8.001, 0.5, (1.92286, 20.88)),
        (-16.12, d19, None),
        (100.605, 0.5, (1.90366, 31.32)),  # 20
        (5.128, 2.3675, (1.48749, 70.44)),
        (-15.903, 5.0636, None),
        (0.0, 1.12, (1.55232, 63.4)),
        (0.0, 0.43, (1.56384, 60.83)),
        (0.0, 1.0, None),  # 25
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.8, None),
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
