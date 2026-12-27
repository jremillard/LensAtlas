"""US9063322B2/example-3: zoom lens, 11 elements, 5.593 to 55.932 mm, f/3.08 to 5.84. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d10, d14, d19
    1: (5.593, 3.08, 1.0, 14.597, 3.12, 1.092),
    2: (17.687, 4.49, 9.965, 7.158, 3.43, 5.166),
    3: (55.932, 5.84, 17.015, 0.8, 4.878, 7.149),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.0071e-03, -1.7854e-05, -1.5312e-06, 3.7732e-08),
    15: (0.0, -7.701e-05, -4.405e-04, 1.8921e-04, -2.285e-05),
    16: (0.0, -2.4944e-03, -9.7573e-04, 4.2773e-04, -6.0655e-05),
}  # fmt: skip


def rows(d5, d10, d14, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.48109, 1.0, (2.00069, 25.46)),  # 1
        (32.56906, 3.5, (1.5924, 68.4)),
        (-64.765941, 0.1, None),
        (19.79452, 2.5, (1.5924, 68.4)),
        (55.026576, d5, None),  # 5
        (-98.921349, 0.6, (1.883, 40.8)),
        (6.932365, 2.69, None),
        (-24.865861, 0.6, (1.883, 40.8)),
        (6.542884, 2.2, (1.84666, 23.78)),
        (-50.294642, d10, None),  # 10
        (5.035184, 2.2, (1.497, 81.36)),
        (-6.706341, 0.7, (2.00069, 25.46)),
        (-9.319617, 1.102, None),
        (0.0, d14, None),  # 14: stop
        (9.142787, 1.6, (1.50957, 56.36)),  # 15
        (-6.59822, 0.4, None),
        (-3.543152, 0.6, (1.883, 40.8)),
        (5.800275, 1.5, (1.58144, 40.89)),
        (-14.64865, d19, None),
        (0.0, 0.9, (1.5168, 64.2)),  # 20
        (0.0, 3.0, None),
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
