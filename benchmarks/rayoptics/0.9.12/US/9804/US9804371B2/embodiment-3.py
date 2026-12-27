"""US9804371B2/embodiment-3: zoom lens, 8 elements, 10.39 to 30 mm, f/2.06 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6

POSITIONS = {  # focal length, F-number, d4, d6, d15, d17
    1: (10.39, 2.06, 16.85, 0.0, 7.14, 5.21),
    2: (15.11, 3.75, 7.99, 1.83, 13.31, 4.29),
    3: (30.0, 5.0, 1.48, -0.03, 29.43, 3.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -6.53999e-05, 1.03279e-06, -5.71107e-09, -3.78941e-11, 4.0026e-13),
    2: (0.266839, -1.18503e-04, -1.74807e-07, 2.7302e-08, -6.24797e-10, 3.65406e-12),
    7: (0.0, -1.12983e-04, -7.23586e-07, 7.23036e-09, -2.33678e-10, 0.0),
    8: (0.0, -2.3936e-05, 4.74398e-07, -7.99165e-09, 0.0, 0.0),
    14: (0.0, -5.22401e-05, 5.66201e-07, -1.72658e-07, 0.0, 0.0),
    17: (0.0, 3.87089e-05, -3.15568e-07, 1.3229e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d6, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-82.319, 1.0, (1.85135, 40.1)),  # 1
        (12.313, 2.85, None),
        (18.373, 1.67, (1.92286, 18.9)),
        (38.592, d4, None),
        (0.0, 0.0, None),  # 5
        (0.0, d6, None),  # 6: stop
        (12.294, 2.44, (1.88202, 37.2)),
        (-100.47, 0.2, None),
        (11.723, 2.39, (1.883, 40.8)),
        (-39.618, 0.5, (1.85478, 24.8)),  # 10
        (6.181, 2.16, None),
        (-14.313, 0.5, (1.80518, 25.5)),
        (-46.991, 1.58, (1.85135, 40.1)),
        (-12.467, 0.3, None),
        (0.0, d15, None),  # 15
        (55.332, 3.27, (1.59201, 67)),
        (-26.618, d17, None),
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
