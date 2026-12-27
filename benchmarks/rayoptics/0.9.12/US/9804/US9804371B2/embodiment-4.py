"""US9804371B2/embodiment-4: zoom lens, 8 elements, 9.05 to 25.91 mm, f/2.06 to 5. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6

POSITIONS = {  # focal length, F-number, d4, d6, d15, d17
    1: (9.05, 2.06, 16.79, 0.0, 6.39, 4.9),
    2: (12.8, 3.85, 9.89, 0.48, 11.52, 4.41),
    3: (25.91, 5.0, 1.53, 0.79, 27.45, 3.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.96667e-05, 1.38945e-06, -2.2121e-08, 1.59528e-10, -4.14457e-13),
    2: (-0.248142, -1.00299e-04, 1.047e-06, -7.61672e-09, -2.87648e-10, 2.99918e-12),
    7: (-0.00651433, -7.75901e-05, -1.08599e-07, 7.39574e-09, 0.0, 0.0),
    8: (0.0, 3.61303e-05, 6.7917e-07, 0.0, 0.0, 0.0),
    17: (0.0, 7.38289e-05, -4.57132e-07, 1.7155e-09, 5.25214e-13, 0.0),
}  # fmt: skip


def rows(d4, d6, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-92.344, 1.0, (1.85135, 40.1)),  # 1
        (10.23, 2.6, None),
        (16.137, 1.99, (1.92286, 18.9)),
        (36.597, d4, None),
        (0.0, 0.0, None),  # 5
        (0.0, d6, None),  # 6: stop
        (10.512, 2.51, (1.85135, 40.1)),
        (232.874, 0.2, None),
        (13.099, 2.4, (1.883, 40.8)),
        (-27.218, 0.45, (1.85478, 24.8)),  # 10
        (6.613, 1.94, None),
        (-20.672, 0.45, (1.64769, 33.8)),
        (27.508, 1.74, (1.883, 40.8)),
        (-19.101, 0.3, None),
        (0.0, d15, None),  # 15
        (48.028, 3.31, (1.59201, 67)),
        (-23.529, d17, None),
        (0.0, 1.09, (1.51633, 64.1)),
        (0.0, 1.65, None),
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
