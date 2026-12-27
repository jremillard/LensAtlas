"""US9052495B2/example-2: zoom lens, 20 elements, 103 to 135.01 mm, f/4.63 to 5.05. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d6, d13, d21, d23, d31, d37
    1: (103.0, 4.63, 18.36, 25.64, 6.45, 11.78, 15.95, 3.62),
    2: (200.04, 5.38, 55.11, 18.19, 7.67, 4.35, 10.32, 22.81),
    3: (389.14, 5.83, 82.79, 2.0, 6.53, 2.58, 1.93, 44.71),
    4: (300.23, 5.4, 76.31, 12.11, 7.22, 1.75, 5.15, 30.76),
    5: (135.01, 5.05, 33.62, 25.07, 7.18, 8.1, 13.06, 14.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    30: (0.0, -2.63885e-06, 2.06157e-09, -3.1931e-11, 1.32055e-13, -2.15406e-16),
    37: (0.0, -5.17375e-06, -3.67487e-09, 4.53339e-12, -4.48407e-13, 1.96504e-15),
}  # fmt: skip


def rows(d6, d13, d21, d23, d31, d37):
    """Surfaces 1 to 40: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (133.194, 2.8, (1.85026, 32.3)),  # 1
        (93.393, 0.1, None),
        (90.658, 8.63, (1.43387, 95.1)),
        (-1158.415, 0.2, None),
        (107.85, 6.26, (1.497, 81.5)),  # 5
        (757.63, d6, None),
        (0.0, 2.0, None),
        (-461.169, 1.4, (1.883, 40.8)),
        (58.361, 3.72, None),
        (-46.939, 1.4, (1.497, 81.5)),  # 10
        (76.13, 0.21, None),
        (76.584, 3.52, (1.85478, 24.8)),
        (-474.498, d13, None),
        (78.859, 5.68, (1.65844, 50.9)),
        (-44.76, 1.5, (1.84666, 23.8)),  # 15
        (-74.397, 2.96, None),
        (-56.144, 2.0, (1.6355, 23.9)),
        (85.837, 0.2, None),
        (63.55, 4.19, (1.6404, 18.9)),
        (-87.085, 1.07, None),  # 20
        (0.0, d21, None),  # 21: stop
        (-40.162, 1.5, (1.6779, 55.3)),
        (-82.655, d23, None),
        (359.184, 3.43, (1.61293, 37)),
        (-53.356, 0.15, None),  # 25
        (-123.752, 1.6, (1.84666, 23.8)),
        (39.012, 1.0, None),
        (41.103, 5.21, (1.51742, 52.4)),
        (-60.656, 0.15, None),
        (34.827, 5.29, (1.51742, 52.4)),  # 30
        (-150.851, d31, None),
        (120.387, 1.35, (1.883, 40.8)),
        (25.099, 1.03, None),
        (37.152, 4.82, (1.72047, 34.7)),
        (-34.402, 0.46, None),  # 35
        (-31.521, 1.35, (1.7725, 49.6)),
        (73.22, d37, None),
        (-126.76, 6.9, (1.61772, 49.8)),
        (-21.011, 1.5, (1.59282, 68.6)),
        (-811.132, 54.55, None),  # 40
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
