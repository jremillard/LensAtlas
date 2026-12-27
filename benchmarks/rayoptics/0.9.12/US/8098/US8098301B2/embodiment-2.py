"""US8098301B2/embodiment-2: zoom lens, 8 elements, 4.64 to 13.23 mm, f/2.87 to 5.6. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d9, d14
    1: (4.64, 2.87, 1.35, 8.7, 3.7),
    2: (7.83, 3.9, 3.39, 3.59, 6.77),
    3: (13.23, 5.6, 1.35, 0.65, 11.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -7.012e-04, -4.62e-05, 4.876e-06, 0.0),
    6: (0.0, -8.232e-04, -3.743e-05, 5.331e-06, -3.509e-08),
    10: (0.0, -1.472e-03, 6.762e-05, -1.869e-05, 5.064e-07),
    11: (0.0, 7.856e-04, 7.633e-05, -2.318e-05, 1.167e-06),
    15: (0.0, 2.55e-03, 0.0, 0.0, 0.0),
    16: (0.0, 7.367e-03, 3.188e-04, -6.024e-05, 4.537e-06),
}  # fmt: skip


def rows(d6, d9, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1300.604, 0.55, (1.847, 23.8)),  # 1: stop
        (9.533, 1.43, None),
        (0.0, 6.7, (1.834, 37.3)),
        (0.0, 0.4, None),
        (75.094, 1.26, (1.583, 30)),  # 5
        (-12.743, d6, None),
        (-7.891, 0.5, (1.53, 55.8)),
        (6.044, 1.34, (1.583, 30)),
        (113.676, d9, None),
        (4.227, 1.75, (1.583, 59.5)),  # 10
        (-10.782, 0.5, None),
        (5.215, 1.62, (1.689, 31.2)),
        (-4.444, 0.6, (1.847, 23.8)),
        (2.582, d14, None),
        (-9.46, 1.7, (1.53, 55.8)),  # 15
        (-3.548, 1.1, None),
        (0.0, 0.5, (1.517, 64.2)),
        (0.0, 0.8, None),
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
