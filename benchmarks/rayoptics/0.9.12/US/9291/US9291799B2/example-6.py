"""US9291799B2/example-6: zoom lens, 9 elements, 3.43 to 9.78 mm, f/2.43 to 4.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d14, d18
    1: (3.43, 2.43, 7.29, 2.05, 1.19),
    2: (5.78, 3.45, 4.16, 0.9, 5.47),
    3: (9.78, 4.66, 0.75, 2.29, 7.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.00933e-04, -2.55067e-05, 0.0, 0.0),
    2: (-0.352, -4.77492e-04, 5.75994e-05, -1.10487e-05, 0.0),
    8: (-2.27, 2.92448e-03, -2.02194e-04, 2.17785e-05, -1.32814e-06),
    9: (5.0, 2.6855e-04, -1.27727e-04, 2.3853e-05, -1.78412e-06),
    13: (0.0, 6.36307e-04, 4.47535e-04, 0.0, 0.0),
    14: (-1.519, 2.04355e-03, 4.78766e-04, 0.0, 0.0),
    15: (0.0, 1.61081e-03, 3.75675e-04, 0.0, 0.0),
    16: (0.0, 4.68874e-03, 6.83603e-04, 0.0, 0.0),
    17: (0.0, 5.92913e-03, 9.28635e-04, 0.0, 0.0),
    18: (0.0, 1.24836e-03, 2.11112e-04, 2.8428e-05, 0.0),
    19: (0.0, -1.72135e-04, -1e-04, 5.71199e-05, 0.0),
    20: (0.0, -1.40792e-04, 1e-04, 6.54713e-05, 0.0),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-293.426, 0.4, (1.7432, 49.29)),  # 1
        (3.527, 1.23, None),
        (0.0, 4.7, (1.883, 40.8)),
        (0.0, 0.19, None),
        (8.85, 0.8, (1.94595, 17.98)),  # 5
        (12.934, d6, None),
        (0.0, -0.5, None),  # 7: stop
        (3.942, 1.46, (1.4971, 81.56)),
        (-33.818, 0.5, None),
        (3.756, 0.93, (1.497, 81.54)),  # 10
        (6.927, 0.4, (2.001, 29.13)),
        (2.959, 0.37, None),
        (5.936, 1.28, (1.53367, 55.82)),
        (-12.536, d14, None),
        (-16.239, 0.78, (1.53367, 55.82)),  # 15
        (-3.786, 0.32, None),
        (-3.172, 0.4, (1.53367, 55.82)),
        (20.485, d18, None),
        (8.44, 0.9, (1.53367, 55.82)),
        (-24.546, 0.3, None),  # 20
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.7, None),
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
