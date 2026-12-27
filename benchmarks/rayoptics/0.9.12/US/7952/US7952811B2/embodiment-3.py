"""US7952811B2/embodiment-3: zoom lens, 6 elements, 3.71 to 17.47 mm, f/2.88 to 6.11. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (3.71, 2.88, 16.769, 2.852, 2.692),
    2: (7.98, 4.11, 6.229, 8.286, 2.757),
    3: (17.47, 6.11, 1.6, 20.432, 1.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.32881e-03, -2.89704e-05, 2.885e-07, -1.13864e-09),
    2: (0.0, -1.52727e-04, 8.73476e-05, -3.14489e-06, 2.87966e-08),
    3: (0.0, -1.58558e-03, 5.64429e-05, -1.46018e-06, 1.84916e-08),
    4: (0.0, -1.07349e-03, 3.48316e-05, -1.04274e-06, 1.84035e-08),
    6: (-2.78854, -7.41696e-04, -2.10556e-04, -3.47834e-06, -4.26293e-06),
    7: (5.20688, -7.61308e-04, -9.30471e-05, -3.01112e-05, 7.58929e-07),
    11: (0.0, 1.05137e-03, -7.59658e-05, 3.83208e-06, -9.45318e-08),
    12: (0.0, 1.80569e-03, -9.26685e-05, 3.6256e-06, -8.20012e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-23.933, 1.05, (1.85135, 40.1)),  # 1
        (7.17, 1.948, None),
        (7.776, 1.6, (2.00178, 19.3)),
        (12.67, d4, None),
        (0.0, 0.5, None),  # 5: stop
        (5.858, 1.9, (1.6935, 53.2)),
        (-10.062, 0.1, None),
        (10.293, 1.2, (1.7945, 45.4)),
        (-39.628, 0.4, (1.7552, 27.5)),
        (3.381, d10, None),  # 10
        (40.886, 1.85, (1.62263, 58.2)),
        (-11.909, d12, None),
        (0.0, 0.3, (1.51872, 64.2)),
        (0.0, 0.72, None),
        (0.0, 0.5, (1.51872, 64.2)),  # 15
        (0.0, 0.6, None),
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
