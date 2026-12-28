"""US8254035B2/embodiment-1: zoom lens, 13 elements, 4.79 to 22.71 mm, f/3.78 to 4.52. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, d7, d14, d17, d20
    1: (4.79, 3.78, 0.458, 12.634, 5.828, 0.532),
    2: (10.87, None, 8.149, 4.953, 3.443, 2.811),
    3: (22.71, 4.52, 12.874, 0.5, 1, 5.065),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (-3.2755, 0.000157343, -1.04566e-06, 1.48855e-08, -2.69615e-10),
    5: (-7.35104, 0.000263614, -3.04861e-06, -1.35431e-07, 1.52047e-09),
    6: (1.47213, 4.90784e-05, 1.72603e-06, -4.8976e-08, 2.42631e-11),
    7: (5.47482, -0.000149428, 8.69062e-06, -4.42315e-08, -6.02755e-10),
    15: (-16.6603, 5.77236e-05, -3.63069e-05, -8.37823e-07, -4.90414e-09),
    16: (15.62558, -0.000347778, -6.95884e-06, -1.55604e-06, 3.39121e-08),
    18: (-0.94317, -0.000273184, 6.06674e-06, -1.79591e-07, 1.75068e-08),
}  # fmt: skip


def rows(d7, d14, d17, d20):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.361, 0.5, (2.00069, 25.46)),  # 1
        (9.769, 2.151, None),
        (40000, 4.775, (1.525, 56.2)),
        (0.0, 4.775, (1.525, 56.2)),
        (-24.613, 0.2, None),  # 5
        (16.5, 2.23, (1.59201, 67.02)),
        (-27.652, d7, None),
        (32.045, 0.419, (1.90366, 31.32)),
        (7.256, 0.868, None),
        (-88.8, 0.3, (1.6935, 53.34)),  # 10
        (7.312, 1.124, (1.94595, 17.98)),
        (127, 0.44, None),
        (-11.235, 0.473, (1.7552, 27.53)),
        (83.425, d14, None),
        (14.44, 1.894, (1.6935, 53.2)),  # 15
        (-21.724, 0.2, None),
        (0.0, d17, None),  # 17: stop
        (10.628, 3.179, (1.59201, 67.02)),
        (-5.5, 0.57, (1.8061, 33.27)),
        (-10.53, d20, None),  # 20
        (31.383, 0.387, (2.00069, 25.46)),
        (5.624, 1.991, None),
        (11.135, 1.79, (1.497, 81.61)),
        (-45.327, 5.735, None),
        (0.0, 0.3, (1.523, 58.6)),  # 25
        (0.0, 2.35, None),
        (0.0, 0.5, (1.55671, 58.56)),
        (0.0, 0.6, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
