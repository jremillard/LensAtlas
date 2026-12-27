"""US7468841B2/embodiment-4: zoom lens, 8 elements, 5.49 to 15.66 mm, f/2.89 to 4.31. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d5, d11
    1: (5.49, 2.89, 28.0, 1.625),
    2: (7.03, 3.11, 20.275, 2.597),
    3: (15.66, 4.31, 5.091, 8.116),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.30402e-04, -1.13744e-06, 1.42352e-08, -4.82316e-10),
    10: (0.0, -5.4954e-04, -9.31411e-06, 1.43193e-07, -1.39597e-08),
    14: (0.0, -2.44021e-04, 2.16086e-05, -9.4657e-07, 1.65544e-08),
}  # fmt: skip


def rows(d5, d11):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (220.116, 1.7, (1.76802, 46.6)),  # 1
        (8.75, 3.0, None),
        (12.545, 1.5, (1.72825, 28.3)),
        (8.69, 3.0, (1.92286, 20.9)),
        (12.553, d5, None),  # 5
        (7.839, 2.5, (1.713, 53.9)),
        (-89.977, 1.0, (1.84666, 23.8)),
        (17.156, 1.0, None),
        (0.0, 1.072, None),  # 9: stop
        (11.408, 3.0, (1.58913, 61.3)),  # 10
        (-91.089, d11, None),
        (22.489, 1.0, (1.63854, 55.4)),
        (5.839, 4.225, None),
        (8.711, 2.18, (1.48749, 70.4)),
        (-56.266, 2.117, None),  # 15
        (0.0, 2.3, (1.5168, 64.2)),
        (0.0, 0.7, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 1.0, None),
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
