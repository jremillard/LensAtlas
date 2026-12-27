"""US8325423B2/example-4: zoom lens, 11 elements, 6.06 to 18.78 mm, f/1.85 to 2.47. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d19, d21
    1: (6.06, 1.85, 0.81, 20.18, 5.69, 3.48),
    2: (12.75, 2.21, 8.28, 6.19, 9.27, 5.48),
    3: (23.49, 2.66, 16.74, 1.28, 15.85, 5.03),
    4: (8.21, 1.97, 3.67, 13.18, 6.64, 4.38),
    5: (18.78, 2.47, 13.13, 2.2, 12.81, 6.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.65903e-04, -4.84257e-06, 3.83218e-08, -3.82278e-10),
    7: (0.0, 7.51457e-05, -4.81271e-06, 6.36274e-09, 9.70635e-11),
    11: (0.0, 1.63367e-05, 7.98464e-08, 0.0, 0.0),
    12: (0.0, 9.89562e-05, 0.0, 0.0, 0.0),
    19: (0.0, 2.58997e-05, -2.09003e-07, 0.0, 0.0),
    20: (0.0, -1.87694e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.599, 1.0, (1.94595, 17.98)),  # 1
        (28.758, 3.4, (1.816, 46.62)),
        (326.912, d3, None),
        (69.595, 1.0, (1.883, 40.76)),
        (8.468, 4.32, None),  # 5
        (-55.584, 0.8, (1.58313, 59.38)),
        (20.238, 2.05, None),
        (23.491, 1.57, (1.92286, 20.88)),
        (143.909, d9, None),
        (0.0, 0.5, None),  # 10: stop
        (14.093, 2.09, (1.85135, 40.1)),
        (-220.843, 0.0, None),
        (0.0, 0.1, None),
        (8.187, 2.38, (1.6516, 58.55)),
        (20.827, 0.6, (1.7552, 27.51)),  # 15
        (6.246, 1.89, None),
        (-35.712, 0.6, (1.74077, 27.79)),
        (12.006, 2.6, (1.58313, 59.38)),
        (-11.961, d19, None),
        (11.612, 2.8, (1.497, 81.54)),  # 20
        (90.909, d21, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 1.02, None),  # 25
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
