"""US9804371B2/embodiment-5: zoom lens, 8 elements, 10.36 to 34.94 mm, f/2.06 to 5. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6

POSITIONS = {  # focal length, F-number, d4, d6, d15, d17
    1: (10.36, 2.06, 16.5, 0.0, 5.86, 5.26),
    2: (14.32, 3.56, 10.58, 0.18, 10.95, 4.56),
    3: (34.94, 5.0, 1.32, -0.03, 32.78, 2.73),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -2.81207e-05, 1.41083e-06, -2.49004e-08, 1.76226e-10, -3.30667e-13),
    2: (-0.254449, -6.03619e-05, 1.07517e-06, -4.9882e-09, -3.58811e-10, 4.04805e-12),
    7: (-0.145588, -6.66498e-05, -2.86358e-07, 2.56849e-09, 0.0, 0.0),
    8: (0.0, 5.93246e-06, 1.77846e-07, 0.0, 0.0, 0.0),
    17: (0.0, 5.14238e-05, -2.27005e-07, -1.71006e-09, 2.27206e-11, 0.0),
}  # fmt: skip


def rows(d4, d6, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-43.194, 1.0, (1.85135, 40.1)),  # 1
        (12.779, 2.17, None),
        (18.922, 1.8, (2.00272, 19.3)),
        (47.661, d4, None),
        (0.0, 0.0, None),  # 5
        (0.0, d6, None),  # 6: stop
        (11.288, 2.21, (1.83481, 42.7)),
        (3755.039, 0.2, None),
        (10.533, 2.65, (1.883, 40.8)),
        (-35.004, 0.45, (1.85478, 24.8)),  # 10
        (6.066, 1.88, None),
        (-43.023, 0.45, (1.64769, 33.8)),
        (-70.845, 2.1, (1.883, 40.8)),
        (-28.678, 0.27, None),
        (0.0, d15, None),  # 15
        (95.172, 3.23, (1.59201, 67)),
        (-20.729, d17, None),
        (0.0, 1.09, (1.51633, 64.1)),
        (0.0, 1.66, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
print(json.dumps(out))
