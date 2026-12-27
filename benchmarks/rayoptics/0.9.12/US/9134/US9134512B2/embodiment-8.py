"""US9134512B2/embodiment-8: zoom lens, 19 elements, 20.14 to 259.66 mm, f/3.31 to 5.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d21, d24, d31, d34
    1: (20.14, 3.31, 0.4, 29.03, 2.01, 8.76, 1.71, 35.83),
    2: (62.85, 4.63, 29.18, 13.26, 6.77, 4.0, 3.11, 52.43),
    3: (259.66, 5.88, 58.42, 0.89, 9.54, 1.23, 0.93, 68.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.24738e-06, 5.98808e-09, -5.81939e-11, 2.17699e-13),
    16: (0.0, 1.23929e-05, 1.15677e-08, -1.10386e-11, 0.0),
    22: (0.0, 4.02281e-06, 3.36811e-09, -2.74174e-10, 2.78737e-12),
    25: (0.0, -2.27904e-05, 2.16566e-08, -3.79959e-11, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d24, d31, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (115.222, 1.13, (1.7495, 35.3)),  # 1
        (55.688, 7.06, (1.497, 81.5)),
        (-500.424, 0.12, None),
        (55.022, 4.92, (1.497, 81.5)),
        (309.513, d5, None),  # 5
        (44.933, 1.2, (1.7725, 49.6)),
        (14.944, 6.53, None),
        (-44.748, 1.15, (1.816, 46.6)),
        (37.931, 0.15, None),
        (26.892, 4.33, (1.84666, 23.9)),  # 10
        (-51.741, 1.59, None),
        (-24.658, 1.09, (1.7725, 49.6)),
        (901.405, d13, None),
        (0.0, 0.82, None),  # 14: stop
        (20.79, 2.99, (1.64769, 33.8)),  # 15
        (151.892, 0.36, None),
        (51.742, 2.22, (1.58144, 40.8)),
        (-803.666, 0.16, None),
        (41.084, 0.9, (1.80518, 25.4)),
        (12.139, 4.59, (1.51633, 64.1)),  # 20
        (662.736, d21, None),
        (-28.06, 2.16, (1.85026, 32.3)),
        (-15.093, 0.91, (1.6968, 55.5)),
        (92.898, d24, None),
        (115.879, 3.87, (1.48749, 70.2)),  # 25
        (-23.514, 0.0, None),
        (62.601, 4.17, (1.497, 81.5)),
        (-30.923, 1.07, (1.84666, 23.9)),
        (198.855, 0.16, None),
        (46.53, 3.89, (1.801, 35)),  # 30
        (-58.894, d31, None),
        (-785.553, 2.43, (1.92286, 18.9)),
        (-49.8, 1.09, (1.883, 40.8)),
        (36.102, d34, None),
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
