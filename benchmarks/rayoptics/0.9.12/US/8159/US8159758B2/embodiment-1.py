"""US8159758B2/embodiment-1: zoom lens, 9 elements, 5.12 to 39.5 mm, f/2.95 to 6.08. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17
    1: (5.12, 2.95, 0.4, 19.26, 5.22, 3.0),
    2: (17.7, 4.46, 7.07, 2.4, 3.82, 10.96),
    3: (39.5, 6.08, 18.31, 1.0, 18.98, 4.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-2.21343, -1.57161e-05, 3.80314e-08, -6.43111e-09, 0.0),
    8: (0.134269, -1.06906e-04, -1.67554e-06, 4.15566e-08, -6.2135e-10),
    11: (-1.40922, -7.25682e-05, -7.02094e-06, 0.0, 0.0),
    12: (-15.9485, -4.18803e-04, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (19.606, 0.9, (1.84666, 23.9)),  # 1
        (16.244, 3.4, (1.59282, 68.6)),
        (75.577, d3, None),
        (46.419, 0.7, (1.883, 40.8)),
        (6.927, 3.23, None),  # 5
        (-26.009, 0.55, (1.84862, 40)),
        (25.79, 0.23, None),
        (12.089, 1.4, (2.00178, 19.3)),
        (46.536, d9, None),
        (0.0, -0.35, None),  # 10: stop
        (7.83, 2.1, (1.58313, 59.4)),
        (-16.38, 0.2, None),
        (4.389, 1.4, (1.6968, 55.5)),
        (8.649, 0.5, (2.00069, 25.5)),
        (3.462, d15, None),  # 15
        (16.516, 1.75, (1.6968, 55.5)),
        (143.428, d17, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.73, None),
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
