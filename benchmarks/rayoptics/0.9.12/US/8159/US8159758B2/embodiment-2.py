"""US8159758B2/embodiment-2: zoom lens, 9 elements, 5.12 to 44.13 mm, f/2.87 to 6.08. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17
    1: (5.12, 2.87, 0.4, 17.22, 5.84, 2.5),
    2: (19.28, 4.37, 12.68, 1.85, 3.8, 11.31),
    3: (44.13, 6.08, 26.54, 1.0, 20.64, 3.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-15.7174, 5.10466e-05, 4.65505e-06, -1.71903e-07, 0.0),
    8: (-0.0831755, -9.6092e-05, 1.24049e-06, -5.51153e-08, -6.2135e-10),
    11: (-1.2961, -8.95252e-05, -5.51173e-06, 0.0, 0.0),
    12: (-14.6404, -3.52317e-04, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.307, 0.9, (1.84666, 23.9)),  # 1
        (19.15, 2.5, (1.59282, 68.6)),
        (88.514, d3, None),
        (72.335, 0.7, (1.883, 40.8)),
        (7.175, 3.06, None),  # 5
        (-23.549, 0.55, (1.76753, 49.3)),
        (27.562, 0.23, None),
        (12.089, 1.4, (2.00178, 19.3)),
        (39.53, d9, None),
        (0.0, -0.35, None),  # 10: stop
        (7.83, 2.1, (1.59201, 67)),
        (-16.38, 0.2, None),
        (4.377, 1.4, (1.6968, 55.5)),
        (8.162, 0.5, (2.00069, 25.5)),
        (3.441, d15, None),  # 15
        (14.841, 1.6, (1.6968, 55.5)),
        (85.847, d17, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.91, None),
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
