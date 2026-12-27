"""US8477230B2/example-1: zoom lens, 6 elements, 6.47 to 24.86 mm, f/2.74 to 6.14. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6

POSITIONS = {  # focal length, F-number, d3, d9, d11
    1: (6.47, 2.74, 14.08, 3.7, 3.09),
    2: (13.34, 4.04, 4.7, 9.61, 2.35),
    3: (24.86, 6.14, 0.3, 18.18, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.145, 7.25318e-05, -1.19008e-06, 2.62337e-08, 0.0),
    2: (0.0, 1.64212e-05, -1.18005e-05, 1.2201e-08, 0.0),
    3: (-0.228, -4.45014e-05, -4.06624e-06, 7.00304e-08, 5.4674e-11),
    4: (-0.097, -4.58138e-04, -3.07424e-05, 2.28084e-06, -5.62682e-08),
    5: (-3.283, 4.32944e-04, -3.85171e-05, 4.06296e-06, -1.40317e-07),
    11: (-0.852, 1.04307e-03, -4.91126e-05, 1.52891e-06, -2.22105e-08),
}  # fmt: skip


def rows(d3, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-13.332, 0.8, (1.52542, 55.78)),  # 1
        (12.259, 0.63, (1.63494, 23.22)),
        (23.856, d3, None),
        (6.08, 1.46, (1.7432, 49.34)),
        (-26.523, 0.1, None),  # 5
        (0.0, 0.1, None),  # 6: stop
        (12.2, 1.23, (1.8061, 40.92)),
        (-8.871, 1.03, (1.72151, 29.23)),
        (3.944, d9, None),
        (-20.0, 1.78, (1.52542, 55.78)),  # 10
        (-5.926, d11, None),
        (0.0, 0.5, (1.52542, 55.78)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 15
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
