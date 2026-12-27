"""US9134512B2/embodiment-1: zoom lens, 19 elements, 18.75 to 270.67 mm, f/3.18 to 5.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d21, d24, d31, d34
    1: (18.75, 3.18, 0.41, 32.24, 1.82, 9.16, 0.94, 35.76),
    2: (59.52, 4.69, 27.22, 15.49, 7.39, 3.59, 0.96, 56.72),
    3: (270.67, 5.88, 58.52, 0.47, 10.06, 0.92, 0.91, 71.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.41662e-06, 4.06417e-09, -5.44223e-11, 1.86232e-13),
    16: (0.0, 1.07693e-05, 1.03287e-08, -1.30214e-11, 0.0),
    22: (0.0, 3.01237e-06, 3.34207e-09, -2.22213e-10, 2.46915e-12),
    25: (0.0, -1.82792e-05, 2.52931e-08, -5.32668e-11, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d24, d31, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (115.267, 1.1, (1.7495, 35.3)),  # 1
        (56.531, 9.15, (1.497, 81.5)),
        (-462.423, 0.12, None),
        (56.973, 5.1, (1.497, 81.5)),
        (339.321, d5, None),  # 5
        (45.434, 1.2, (1.7725, 49.6)),
        (15.218, 7.47, None),
        (-37.803, 1.09, (1.816, 46.6)),
        (36.183, 0.15, None),
        (27.918, 4.6, (1.84666, 23.9)),  # 10
        (-47.92, 1.57, None),
        (-23.87, 0.87, (1.7725, 49.6)),
        (-245.672, d13, None),
        (0.0, 0.66, None),  # 14: stop
        (21.615, 2.76, (1.64769, 33.8)),  # 15
        (141.673, 1.23, None),
        (55.773, 2.71, (1.58144, 40.8)),
        (-333.154, 0.09, None),
        (42.193, 0.9, (1.80518, 25.4)),
        (12.349, 5.01, (1.51633, 64.1)),  # 20
        (-275.204, d21, None),
        (-29.049, 2.07, (1.85026, 32.3)),
        (-15.359, 0.76, (1.6968, 55.5)),
        (81.782, d24, None),
        (83.0, 3.49, (1.48749, 70.2)),  # 25
        (-26.399, 0.0, None),
        (117.198, 4.05, (1.497, 81.5)),
        (-23.283, 1.05, (1.84666, 23.9)),
        (-152.463, 0.14, None),
        (58.079, 3.55, (1.801, 35)),  # 30
        (-50.647, d31, None),
        (-372.933, 2.79, (1.84666, 23.9)),
        (-34.747, 1.07, (1.816, 46.6)),
        (33.628, d34, None),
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
