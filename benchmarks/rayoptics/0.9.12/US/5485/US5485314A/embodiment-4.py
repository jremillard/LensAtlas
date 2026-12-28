"""US5485314A/embodiment-4: zoom lens, 7 elements, 28.8 to 77.6 mm, f/3.4 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d5, d13
    1: (28.8, 3.4, 39.2856, 42.8187),
    2: (50, None, 13.4711, 58.9639),
    3: (77.6, 5.8, 0.9985, 79.9811),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (-0.3431, -4.309e-06, -1.4986e-08, 2.6086e-11, -2.6365e-13),
}  # fmt: skip


def rows(d5, d13):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (97.086, 2.2, (1.77279, 49.5)),  # 1
        (19.5, 0.03, (1.49712, 55.9)),
        (16.891, 7.81, None),
        (26.633, 3.8, (1.80458, 25.5)),
        (42.414, d5, None),  # 5
        (25.554, 4.1, (1.64, 60)),
        (-186.207, 0.73, None),
        (0.0, 0.67, None),  # 8: stop
        (22.446, 3.45, (1.5168, 64.1)),
        (267.68, 0.7, None),  # 10
        (-61.313, 6.85, (1.79504, 28.6)),
        (18.917, 1.35, None),
        (141.576, 2.45, (1.64831, 33.7)),
        (-29.366, d13, None),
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
