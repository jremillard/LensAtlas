"""US7872808B2/embodiment-8: zoom lens, 9 elements, 5.25 to 34.4 mm, f/2.88 to 4.75. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d3, d7, d11, d15, d17, d19
    1: (5.25, 2.88, 0.88, 17.65, 0.98, 0.86, 7.1, 1.718477),
    2: (15.5, 3.89, 7.49, 3.57, 1.47, 5.64, 10.99, 1.717992),
    3: (34.4, 4.75, 15.91, 1.66, 1.71, 21.7, 7.99, 1.719732),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-634516000000.0, 4.29447e-06, -2.53297e-08, 2.06264e-10, -6.71335e-13),
    4: (1290.95, -5.22927e-05, 2.08314e-07, 1.32657e-09, -2.07333e-11),
    5: (-0.651524, 6.91311e-05, 6.20573e-07, -2.35829e-08, 4.6857e-10),
    9: (0.0, -6.43062e-04, -2.09563e-05, -4.94178e-06, 3.40676e-07),
    11: (-4.75553, 1.47296e-03, -7.54988e-05, 0.0, 0.0),
    16: (1.20175, -4.41475e-05, -3.36407e-07, -2.792e-09, 0.0),
}  # fmt: skip


def rows(d3, d7, d11, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.308, 3.6, (1.755, 71.5)),  # 1
        (-243.826, 0.05, (1.62524, 25.2)),
        (17050.15, d3, None),
        (342.642, 0.8, (1.8352, 53)),
        (5.915, 1.52, None),  # 5
        (8.642, 1.82, (2.14352, 17.8)),
        (9.914, d7, None),
        (0.0, 0.1, None),  # 8: stop
        (8.73, 2.2, (1.7859, 44.2)),
        (-120.732, 0.91, (1.68893, 31.1)),  # 10
        (8.326, d11, None),
        (43.351, 1.74, (1.6968, 55.5)),
        (-6.37, 0.1, None),
        (935.073, 0.5, (1.80518, 25.4)),
        (10.218, d15, None),  # 15
        (15.885, 1.99, (1.864, 40.6)),
        (-172.233, d17, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d19, None),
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
