"""US7505210B2/embodiment-1: zoom lens, 9 elements, 6 to 16.8 mm, f/4 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d6, d10, d16, d18
    1: (6.0, 3.995, 0.5, 8.213, 0.7, 5.045),
    2: (9.0, 4.339, 3.914, 4.799, 1.996, 3.749),
    3: (16.8, 5.046, 8.213, 0.5, 4.649, 1.096),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 2.91e-05, -7.93e-07, -5.78e-08, 1.13e-09),
    6: (0.0, -4.26e-05, -2.11e-06, -7.83e-08, 1.15e-09),
    12: (0.0, -2.15e-04, 6.96e-05, -1.76e-05, 3.2e-06),
    13: (0.0, 3.67e-04, 8.94e-05, -2.15e-05, 3.78e-06),
    19: (0.0, -4.56e-04, 1.2e-05, -4.55e-07, 6.49e-10),
    20: (0.0, 3.75e-04, 2.84e-06, 2.73e-07, -1.22e-08),
}  # fmt: skip


def rows(d6, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (9.171, 0.522, (1.9229, 20.88)),  # 1
        (5.571, 1.948, None),
        (0.0, 8.0, (1.9037, 31.31)),
        (0.0, 0.2, None),
        (49.94, 1.712, (1.6935, 53.201)),  # 5
        (-11.126, d6, None),
        (-12.687, 0.401, (1.7725, 49.624)),
        (4.803, 0.2, None),
        (5.188, 0.862, (1.9229, 20.88)),
        (11.312, d10, None),  # 10
        (0.0, 1.2, None),  # 11: stop
        (11.118, 1.173, (1.7725, 49.624)),
        (-8.613, 2.338, None),
        (-5.217, 0.4, (1.7174, 29.501)),
        (8.57, 1.857, (1.4875, 70.441)),  # 15
        (-4.137, d16, None),
        (-6.514, 0.4, (1.835, 42.984)),
        (-109.938, d18, None),
        (18.119, 2.631, (1.4875, 70.441)),
        (-6.664, 9.032, None),  # 20
        (0.0, 1.1, (1.5168, 64.198)),
        (0.0, 0.8, None),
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
