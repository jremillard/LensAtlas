"""US12517336B2/embodiment-1: zoom lens, 30 elements, 14 to 610.5 mm, f/2.87 to 5.63. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 30

POSITIONS = {  # focal length, F-number, d14, d20, d22, d27, d29
    1: (14.0, 2.87, 3.49, 4.79, 127.79, 7.63, 4.21),
    2: (93.4, 2.89, 93.7, 5.91, 9.14, 28.49, 10.66),
    3: (610.5, 5.63, 124.58, 7.11, 10.74, 1.0, 4.47),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -1.27407e-06, 8.94995e-10, 2.30993e-11, 7.95369e-14, -9.1251e-16),
    28: (-5.07198, -8.97124e-07, 1.59409e-10, -7.09152e-13, 1.86675e-15, -2.09687e-18),
}  # fmt: skip


def rows(d14, d20, d22, d27, d29):
    """Surfaces 1 to 59: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (247.138, 3.0, (1.8515, 40.8)),  # 1
        (133.165, 1.26, None),
        (132.802, 11.4, (1.43387, 95.1)),
        (669.149, 5.33, None),
        (-2470.405, 3.0, (1.51633, 64.1)),  # 5
        (184.859, 2.78, None),
        (203.652, 12.13, (1.43387, 95.1)),
        (-596.377, 12.48, None),
        (296.752, 6.85, (1.43387, 95.1)),
        (1283.579, 0.2, None),  # 10
        (141.89, 15.62, (1.43387, 95.1)),
        (-811.464, 4.13, None),
        (114.044, 6.82, (1.43875, 94.7)),
        (194.511, d14, None),
        (103.818, 1.0, (2.001, 29.1)),  # 15
        (24.062, 10.06, None),
        (-34.726, 0.9, (1.43875, 94.9)),
        (49.334, 1.28, None),
        (40.427, 8.15, (1.85478, 24.8)),
        (-61.575, d20, None),  # 20
        (-38.262, 1.1, (1.6516, 58.5)),
        (88.021, d22, None),
        (-79.009, 1.0, (1.816, 46.6)),
        (72.87, 4.34, (1.85478, 24.8)),
        (-107.623, 0.86, None),  # 25
        (-70.723, 1.0, (1.8919, 37.1)),
        (-414.367, d27, None),
        (141.889, 5.77, (1.64, 60.1)),
        (-55.992, d29, None),
        (0.0, 1.22, None),  # 30: stop
        (113.572, 3.68, (1.59522, 67.7)),
        (214.632, 0.2, None),
        (68.348, 7.64, (1.497, 81.5)),
        (-62.345, 1.3, (1.8081, 22.8)),
        (217.09, 1.94, None),  # 35
        (274.04, 1.3, (1.7725, 49.6)),
        (64.494, 0.8, None),
        (43.72, 4.18, (1.8081, 22.8)),
        (73.669, 5.53, None),
        (476.847, 3.3, (1.883, 40.8)),  # 40
        (-364.853, 1.99, None),
        (388.56, 1.78, (1.51633, 64.1)),
        (106.026, 40.38, None),
        (67.109, 5.35, (1.43875, 94.9)),
        (-47.992, 0.5, None),  # 45
        (63.062, 5.9, (1.43875, 94.9)),
        (-30.033, 1.2, (1.64, 60.1)),
        (52.05, 20.0, None),
        (-26.789, 1.2, (1.6516, 58.5)),
        (-41.033, 16.49, None),  # 50
        (44.654, 1.2, (1.883, 40.8)),
        (21.883, 8.87, (1.56732, 42.8)),
        (-78.203, 3.36, None),
        (-35.177, 4.49, (1.43875, 94.9)),
        (-19.665, 1.2, (1.6516, 58.5)),  # 55
        (-24.163, 4.87, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, 8.1, None),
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
