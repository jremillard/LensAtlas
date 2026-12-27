"""US9804371B2/embodiment-2: zoom lens, 8 elements, 10.38 to 30 mm, f/2.06 to 4.9. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6

POSITIONS = {  # focal length, F-number, d4, d6, d15, d17
    1: (10.38, 2.06, 16.72, 0.0, 7.42, 5.2),
    2: (15.05, 3.75, 8.04, 1.79, 13.79, 4.09),
    3: (30.0, 4.9, 1.41, -0.06, 30.02, 2.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -6.00714e-05, 9.48455e-07, -5.40961e-09, -3.59022e-11, 3.96262e-13),
    2: (0.211723, -1.16286e-04, -2.86255e-07, 2.77229e-08, -6.32914e-10, 3.83216e-12),
    7: (0.0, -1.27092e-04, -1.64931e-06, 5.16661e-09, 4.11488e-10, 0.0),
    8: (0.0, -1.70868e-05, -1.18433e-06, 4.19252e-08, 0.0, 0.0),
    14: (0.0, -1.06952e-04, 1.29357e-07, -2.96354e-07, 0.0, 0.0),
    17: (0.0, 3.41929e-05, -2.95225e-07, 1.2783e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d6, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-78.561, 1.0, (1.85135, 40.1)),  # 1
        (12.165, 2.8, None),
        (18.776, 1.7, (1.92286, 18.9)),
        (42.161, d4, None),
        (0.0, 0.0, None),  # 5
        (0.0, d6, None),  # 6: stop
        (11.768, 2.44, (1.88202, 37.2)),
        (-121.336, 0.2, None),
        (11.842, 2.25, (1.883, 40.8)),
        (-54.983, 0.5, (1.85478, 24.8)),  # 10
        (5.89, 2.26, None),
        (-16.098, 0.5, (1.80518, 25.5)),
        (-77.129, 1.52, (1.85135, 40.1)),
        (-12.375, 0.35, None),
        (0.0, d15, None),  # 15
        (48.509, 3.25, (1.59201, 67)),
        (-29.208, d17, None),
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
