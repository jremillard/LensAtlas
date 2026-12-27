"""US9753263B2/embodiment-1: zoom lens, 9 elements, 2.94 to 11.38 mm, f/1.26 to 3.1. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d5, d8, d18
    1: (2.94, 1.26, 13.64, 10.2, 1.65),
    2: (11.38, 3.1, 3.06, 0.55, 11.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.59e-05, 3.72e-07, -1.36e-08, 4.51e-11),
    9: (-0.2738, -2.14e-05, -3.11e-06, 7.31e-08, -1.43e-09),
    10: (0.0, 2.61e-04, -2.88e-06, 8.04e-08, -1.11e-09),
    17: (0.1393, -9.01e-04, -7.65e-05, 5.69e-07, -1.59e-07),
    18: (0.0, -1.07e-03, -1.09e-04, 2.01e-06, 3.14e-08),
}  # fmt: skip


def rows(d5, d8, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.236, 0.8, (2.001, 29.134)),  # 1
        (6.684, 6.28, None),
        (-15.926, 0.65, (1.5928, 68.6244)),
        (15.926, 1.89, (2.0027, 19.317)),
        (150.122, d5, None),  # 5
        (0.0, 0.21, (1.518, 74.6)),
        (0.0, 0.0, None),  # 7: stop
        (0.0, d8, None),
        (8.224, 2.7, (1.5533, 71.6846)),
        (82.322, 0.15, None),  # 10
        (8.35, 3.48, (1.437, 95.1004)),
        (-28.784, 0.15, None),
        (27.905, 1.54, (2.1041, 17.018)),
        (-44.844, 0.6, (2.0006, 25.458)),
        (4.8, 2.88, (1.437, 95.1004)),  # 15
        (-21.523, 0.15, None),
        (10.91, 2.08, (2.0017, 19.324)),
        (10.625, d18, None),
        (0.0, 1.3, (1.523, 58.5876)),
        (0.0, 2.2, None),  # 20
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
