"""US9285570B2/example-9: zoom lens, 11 elements, 5.06 to 24.29 mm, f/1.66 to 2.75. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d18, d20
    1: (5.06, 1.66, 0.3, 21.19, 3.73, 3.85),
    2: (11.08, 2.11, 6.8, 7.72, 5.16, 6.78),
    3: (24.29, 2.75, 15.76, 1.67, 10.47, 8.25),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -1.31857e-04, -2.6464e-08, -3.53586e-08),
    12: (0.0, 2.94426e-05, 3.87098e-07, -2.11287e-08),
    18: (0.0, -4.19872e-05, 3.8697e-06, -2.50064e-07),
    19: (0.0, -1.00184e-04, 5.05708e-07, -4.91562e-09),
}  # fmt: skip


def rows(d3, d9, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.075, 0.6, (1.84666, 23.78)),  # 1
        (23.0, 2.84, (1.72916, 54.68)),
        (-1300.138, d3, None),
        (233.228, 0.7, (1.883, 40.76)),
        (8.384, 4.83, None),  # 5
        (-23.708, 0.6, (1.883, 40.76)),
        (50.71, 0.2, None),
        (23.688, 1.57, (1.92286, 18.9)),
        (-95.265, d9, None),
        (0.0, 0.1, None),  # 10: stop
        (9.233, 2.07, (1.8061, 40.92)),
        (7180.221, 0.6, None),
        (8.833, 1.66, (1.883, 40.76)),
        (67.747, 0.4, (1.8081, 22.76)),
        (5.247, 2.2, None),  # 15
        (93.595, 0.4, (1.6398, 34.46)),
        (9.237, 1.37, (1.58313, 59.38)),
        (-52.709, d18, None),
        (10.837, 1.9, (1.52542, 55.78)),
        (70.0, d20, None),  # 20
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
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
