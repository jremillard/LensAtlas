"""US7872808B2/embodiment-5: zoom lens, 8 elements, 5.13 to 38.99 mm, f/2.6 to 5.81. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d3, d7, d13, d15, d17
    1: (5.13, 2.6, 0.66, 21.52, 7.51, 1.41, 1.493686),
    2: (16.93, 3.95, 9.44, 4.79, 12.91, 4.99, 1.503347),
    3: (38.99, 5.81, 19.16, 0.86, 24.75, 4.39, 1.551622),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (4.0257, 2.57307e-06, -5.48547e-08, 1.70269e-09, -1.39215e-11),
    4: (0.0, 1.80934e-04, -2.98911e-06, 6.71609e-09, 6.06367e-12),
    5: (0.0492328, -1.35892e-04, 4.76631e-06, 9.24951e-08, -1.29227e-08),
    6: (0.0, -4.97175e-04, 4.57313e-06, -7.32617e-09, -1.20111e-09),
    7: (0.0, -5.46487e-04, 1.89096e-06, 8.82915e-08, -2.32868e-09),
    9: (-0.00786031, -5.15543e-04, -1.49767e-05, 3.07034e-07, 0.0),
    10: (-9.28821, 1.43436e-04, -5.85147e-06, 5.3954e-07, 0.0),
    14: (-12.2705, -5.55275e-04, -3.57614e-05, 1.26339e-06, -5.48372e-08),
    15: (0.0, -1.1493e-03, -8.90277e-06, 3.21463e-08, -1.26907e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (130.429, 2.42, (1.8352, 53)),  # 1
        (-42.262, 0.05, (1.62524, 25.2)),
        (-92.408, d3, None),
        (-119.469, 0.8, (1.8352, 53)),
        (6.742, 2.52, None),  # 5
        (12.805, 1.79, (2.2326, 16.9)),
        (17.589, d7, None),
        (0.0, -0.6, None),  # 8: stop
        (5.695, 1.74, (1.56907, 71.3)),
        (-24.451, 0.1, None),  # 10
        (5.205, 1.03, (1.497, 81.5)),
        (6.718, 0.5, (1.84666, 23.8)),
        (3.686, d13, None),
        (16.461, 1.6, (1.864, 40.6)),
        (68.918, d15, None),  # 15
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d17, None),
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
