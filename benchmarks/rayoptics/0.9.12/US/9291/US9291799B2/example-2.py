"""US9291799B2/example-2: zoom lens, 9 elements, 3.45 to 9.82 mm, f/2.45 to 4.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d14, d18
    1: (3.45, 2.45, 7.11, 1.64, 1.3),
    2: (5.81, 3.51, 4.1, 1.01, 4.94),
    3: (9.82, 4.77, 0.78, 2.03, 7.23),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.179, -2.62914e-03, -4.45919e-05, -1.63156e-05),
    8: (-2.205, 4.87045e-03, -1.82169e-04, 0.0),
    9: (-3.559, 6.08844e-04, -1.12952e-04, 0.0),
    13: (0.0, -4.24897e-03, -3.38158e-04, 0.0),
    14: (-5.0, -2.77515e-03, 1.10596e-04, 0.0),
    16: (0.0, -7.19754e-03, -9.93372e-04, 0.0),
    17: (0.0, -7.64145e-03, -9.4826e-04, 0.0),
    19: (0.0, -1.18464e-03, 4.52097e-05, 0.0),
    20: (0.0, 5e-04, 1e-04, 0.0),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (200.0, 0.4, (1.73007, 51.7)),  # 1
        (3.207, 1.17, None),
        (0.0, 4.65, (1.883, 40.8)),
        (0.0, 0.22, None),
        (9.212, 0.8, (1.94595, 17.98)),  # 5
        (14.649, d6, None),
        (0.0, -0.5, None),  # 7: stop
        (3.398, 1.85, (1.55337, 70.47)),
        (-13.211, 0.1, None),
        (14.756, 1.53, (1.49737, 81.45)),  # 10
        (-9.224, 0.4, (1.9107, 34.62)),
        (3.15, 0.22, None),
        (3.356, 1.06, (1.53367, 55.82)),
        (-5.762, d14, None),
        (-12.426, 0.79, (1.53367, 55.82)),  # 15
        (-4.493, 0.43, None),
        (-3.051, 0.4, (1.53367, 55.82)),
        (23.74, d18, None),
        (10.346, 0.84, (1.63493, 23.9)),
        (-14.948, 0.3, None),  # 20
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.7, None),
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
