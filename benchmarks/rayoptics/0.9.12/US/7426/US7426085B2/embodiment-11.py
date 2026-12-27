"""US7426085B2/embodiment-11: zoom lens, 13 elements, 5.6 to 55.94 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d12, d18, d20, d25; F/4 is assumed, no result depends on it
    1: (5.6, 4.0, 0.6, 22.459, 6.295, 10.884, 1.087756),
    2: (17.78, 4.0, 12.631, 9.128, 9.908, 20.602, 1.087775),
    3: (55.94, 4.0, 23.49, 1.9, 13.587, 24.151, 1.10152),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.41372e-04, 1.7801e-06, -9.48659e-08, -1.63084e-10),
    14: (0.0, -6.03592e-05, 8.76463e-08, -1.11835e-08, 5.17256e-11),
    19: (0.0, -6.10466e-05, 4.15704e-07, 8.08493e-09, -5.08154e-10),
}  # fmt: skip


def rows(d5, d12, d18, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.585, 1.0, (1.84666, 23.78)),  # 1
        (28.527, 4.273, (1.48749, 70.45)),
        (0.0, 0.15, None),
        (30.408, 3.471, (1.7725, 49.65)),
        (106.799, d5, None),  # 5
        (131.939, 0.65, (1.834, 37.35)),
        (7.696, 2.587, None),
        (0.0, 10.1, (1.60602, 57.44)),
        (25.174, 0.711, None),
        (-35.648, 0.65, (1.7725, 49.65)),  # 10
        (14.715, 2.0, (1.84666, 23.78258)),
        (-48.522, d12, None),  # 12: stop
        (0.0, 1.6, None),
        (11.653, 2.0, (1.74993, 45.37)),
        (4504.53, 2.46, None),  # 15
        (9.179, 1.8, (1.6516, 58.44)),
        (33.066, 0.6, (1.84666, 23.78)),
        (6.653, d18, None),
        (12.293, 2.0, (1.48749, 70.45)),
        (82.68, d20, None),  # 20
        (12.182, 2.2, (1.6968, 55.48)),
        (-12.182, 0.6, (1.78472, 25.72)),
        (54.321, 0.5, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
