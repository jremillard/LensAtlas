"""US7333274B2/example-3: zoom lens, 8 elements, 6.077 to 17.355 mm, f/1.84 to 2.24. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d8, d14, d16
    1: (6.077, 1.84, 1.0, 14.52, 3.75, 3.28),
    2: (10.502, 2.05, 7.48, 5.69, 4.43, 5.18),
    3: (17.355, 2.24, 16.09, 1.64, 7.16, 6.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.338, -1.6776e-04, -1.01067e-06, -1.54472e-07, 0.0),
    11: (-14.065, -1.47944e-04, -1.16748e-06, -1.26121e-07, 0.0),
    15: (2.162, -1.39058e-04, -9.02918e-08, 6.40694e-08, -1.98927e-09),
    16: (-38.549, 1.29933e-04, 8.03738e-07, 1.70648e-07, -2.88993e-09),
}  # fmt: skip


def rows(d2, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.793, 4.8, (1.48749, 70.23)),  # 1
        (172.819, d2, None),
        (28.34, 1.3, (1.90366, 31.31)),
        (7.773, 3.48, None),
        (-78.545, 1.0, (1.816, 46.62)),  # 5
        (15.477, 1.54, None),
        (15.956, 2.6, (1.92286, 18.9)),
        (73.792, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (12.637, 3.0, (1.8061, 40.73)),  # 10
        (-33.558, 0.3, None),
        (9.979, 3.3, (1.7725, 49.6)),
        (-102.518, 0.9, (1.92286, 18.9)),
        (5.866, d14, None),
        (12.579, 3.0, (1.81474, 37.03)),  # 15
        (-79.82, d16, None),
        (0.0, 0.95, (1.54771, 62.84)),
        (0.0, 0.6, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 1.01, None),  # 20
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
