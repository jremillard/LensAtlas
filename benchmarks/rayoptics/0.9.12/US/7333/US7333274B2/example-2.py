"""US7333274B2/example-2: zoom lens, 8 elements, 6.036 to 17.569 mm, f/1.84 to 2.25. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d8, d14, d16
    1: (6.036, 1.84, 1.0, 14.72, 4.0, 2.4),
    2: (10.036, 2.01, 7.78, 6.6, 4.41, 3.95),
    3: (17.569, 2.25, 16.27, 1.48, 6.92, 5.15),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.745, -7.12068e-05, -2.50846e-07, -9.36369e-08, 0.0),
    11: (-6.961, -4.69818e-05, -9.69203e-07, -7.71201e-08, 0.0),
    15: (2.346, -1.80684e-04, -4.97044e-06, 1.8491e-07, -4.67999e-09),
    16: (-50.0, 5.6725e-05, 7.71481e-07, 1.45774e-08, 0.0),
}  # fmt: skip


def rows(d2, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.743, 4.8, (1.497, 81.54)),  # 1
        (237.149, d2, None),
        (29.187, 1.4, (2.0033, 28.27)),
        (7.467, 3.91, None),
        (-32.614, 1.3, (1.7725, 49.6)),  # 5
        (16.61, 0.34, None),
        (14.576, 2.6, (1.92286, 20.88)),
        (-202.956, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (11.593, 3.0, (1.8061, 40.73)),  # 10
        (-35.595, 0.3, None),
        (9.122, 3.3, (1.7725, 49.6)),
        (-19.178, 0.86, (1.92286, 20.88)),
        (5.461, d14, None),
        (12.339, 3.0, (1.81474, 37.03)),  # 15
        (-78.327, d16, None),
        (0.0, 0.95, (1.54771, 62.84)),
        (0.0, 0.6, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 1.0, None),  # 20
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
