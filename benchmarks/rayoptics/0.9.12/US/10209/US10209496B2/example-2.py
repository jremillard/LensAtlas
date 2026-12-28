"""US10209496B2/example-2: zoom lens, 14 elements, 6.5 to 95 mm, f/3 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d6, d13, d14, d24
    1: (6.5, 3.0, 0.89, 35.93, 13.22, 6.68),
    2: (24.8, 3.25, 23.35, 13.48, 7.06, 12.84),
    3: (95.0, 3.5, 36.39, 0.43, 0.17, 19.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -4.45e-05, -2.95e-06, -5.59e-09, 4.52e-10),
    16: (0.0, 5.95e-05, -2.53e-06, -9.19e-09, 7.29e-10),
}  # fmt: skip


def rows(d6, d13, d14, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.96, 1.6, (1.801, 35)),  # 1
        (39.52, 5.22, (1.439, 94.9)),
        (-160.57, 0.15, None),
        (33.18, 6.44, (1.497, 81.5)),
        (-78.57, 1.0, (1.487, 70.2)),  # 5
        (79.91, d6, None),
        (901.89, 0.75, (1.883, 40.8)),
        (11.99, 4.31, None),
        (-14.02, 0.75, (1.497, 81.5)),
        (14.98, 3.26, (1.804, 39.6)),  # 10
        (-14.98, 0.42, None),
        (-12.45, 0.5, (1.497, 81.5)),
        (58.33, d13, None),
        (0.0, d14, None),  # 14: stop
        (15.88, 1.8, (1.583, 59.4)),  # 15
        (14.7, 0.15, None),
        (11.56, 4.87, (1.497, 81.5)),
        (-17.03, 0.32, None),
        (-491.32, 1.0, (1.583, 59.4)),
        (6.37, 4.17, (1.497, 81.5)),  # 20
        (38.61, 2.0, None),
        (58.1, 2.02, (1.497, 81.5)),
        (-10.99, 0.6, (1.834, 37.2)),
        (-23.37, d24, None),
        (0.0, 8.0, (1.516, 64.1)),  # 25
        (0.0, 3.95, None),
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
