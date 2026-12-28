"""US20150185495A1/table-1: zoom lens, 12 elements, 18.11 to 50.92 mm, f/3.62 to 5.72. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d7, d13, d17, d22
    1: (18.11, 3.62, 32.88, 2.87, 13.06, 38.5814),
    2: (43.19, 5.12, 5.45, 10.64, 5.29, 59.503),
    3: (50.92, 5.72, 2.93, 12.4, 3.53, 65.8586),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (-2.0, 2.55993e-05, 4.63315e-08, -2.476e-11, 6.32636e-13),
}  # fmt: skip


def rows(d7, d13, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.44, 2.0, (1.58913, 61.22)),  # 1
        (15.9, 0.17, (1.55389, 38.09)),
        (13.749, 10.0, None),
        (-284.727, 1.5, (1.65844, 50.84)),
        (39.34, 2.7, None),  # 5
        (31.807, 2.8, (1.84666, 23.78)),
        (65.687, d7, None),
        (-169.197, 2.0, (1.61272, 58.54)),
        (-33.549, 1.0, None),
        (18.465, 0.9, (1.902, 25.26)),  # 10
        (13.324, 0.4, None),
        (13.85, 3.8, (1.59319, 67.9)),
        (205.7, d13, None),
        (0.0, 1.5, None),  # 14: stop
        (-66.54, 2.6, (1.80518, 25.45)),  # 15
        (-13.193, 0.8, (1.834, 37.18)),
        (52.452, d17, None),
        (-110.104, 2.8, (1.48749, 70.31)),
        (-17.37, 0.1, None),
        (81.55, 4.2, (1.5168, 63.88)),  # 20
        (-15.015, 1.3, (1.834, 37.18)),
        (-54.306, d22, None),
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
