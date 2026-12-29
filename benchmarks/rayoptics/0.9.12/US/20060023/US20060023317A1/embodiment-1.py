"""US20060023317A1/embodiment-1: zoom lens, 17 elements, 17.55 to 82.48 mm, f/4 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d14, d20, d25, d30
    1: (17.55, 4.0, 2.15, 14.25, 4.28, 0.8, 8.51, 38.0836),
    2: (35, 4.45, 14.6, 8.92, 1.72, 5.17, 4.14, 45.2694),
    3: (82.48, 5.77, 29.74, 2.92, 1.74, 8.72, 0.59, 50.867),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    26: (2.291, -7.384e-06, 9.674e-09, -1.371e-10, 2.396e-13, 8.332e-16),
    27: (-0.1619, 1.514e-05, 3.849e-08, -1.638e-10, 3.147e-13, 1.097e-15),
}  # fmt: skip


def rows(d5, d13, d14, d20, d25, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (103.77, 1.4, (1.8467, 23.9)),  # 1
        (47.288, 7.75, (1.6031, 60.6)),
        (0.0, 0.12, None),
        (42.152, 5.6, (1.734, 51.5)),
        (133.136, d5, None),  # 5
        (154.643, 1.2, (1.7725, 49.6)),
        (10.222, 5.02, None),
        (-92.741, 1.0, (1.883, 40.8)),
        (26.583, 0.15, None),
        (16.82, 5.5, (1.8052, 25.4)),  # 10
        (-42.034, 0.05, None),
        (-39.123, 1.0, (1.804, 46.6)),
        (52.275, d13, None),
        (0.0, d14, None),  # 14: stop
        (47.384, 0.8, (1.72, 50.2)),  # 15
        (13.423, 2.85, (1.4875, 70.2)),
        (-69.538, 0.15, None),
        (22.286, 4.3, (1.4875, 70.2)),
        (-11.903, 0.9, (1.6889, 31.1)),
        (-18.297, d20, None),  # 20
        (-64.282, 2.0, (1.8467, 23.9)),
        (-17.706, 0.8, (1.762, 40.1)),
        (79.572, 8.7, None),
        (-17.203, 1.2, (1.6031, 60.6)),
        (-31.365, d25, None),  # 25
        (45.342, 8.25, (1.5831, 59.4)),
        (-18.94, 2.01, None),
        (-28.057, 3.5, (1.4875, 70.2)),
        (-17.051, 2.1, (1.8467, 23.9)),
        (-34.364, d30, None),  # 30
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


# Where the F-number is not given, 4 is used. No result depends on it.
out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / (f_number or 4))
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
