"""US11106021B2/example-5: zoom lens, 24 elements, 8.095 to 187.068 mm, f/1.89 to 2.96. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25

POSITIONS = {  # focal length, F-number, d12, d21, d24, d32
    1: (8.095, 1.89, 1.036, 51.312, 10.099, 34.796),
    2: (59.739, 1.89, 44.031, 2.948, 14.288, 35.976),
    3: (187.068, 2.96, 52.38, 3.066, 1.393, 40.405),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    6: (0.0, 1.005294e-07, 5.152215e-11, -1.7490134e-13, 3.7973078e-16, -4.8615002e-19, 3.8280238e-22, -1.8028238e-25, 4.5969112e-29, -4.7850097e-33),
    13: (0.0, 4.8215119e-06, -2.3555604e-08, 6.0363095e-10, -1.7467297e-11, 3.4205709e-13, -3.8657172e-15, 2.4362214e-17, -7.9834448e-20, 1.0600242e-22),
}  # fmt: skip


def rows(d12, d21, d24, d32):
    """Surfaces 1 to 46: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-156.56421, 2.0, (1.8061, 33.27)),  # 1
        (221.88779, 1.481, None),
        (237.53179, 11.07, (1.43387, 95.18)),
        (-168.43113, 0.12, None),
        (373.95224, 6.92, (1.437, 95.1)),  # 5
        (-275.4858, 7.246, None),
        (148.64138, 8.14, (1.43387, 95.18)),
        (-485.06373, 0.12, None),
        (125.26147, 9.87, (1.437, 95.1)),
        (-257.81028, 0.6, None),  # 10
        (57.60531, 4.79, (1.76385, 48.49)),
        (91.88531, d12, None),
        (79.37067, 0.9, (2.00099, 28.39)),
        (14.28492, 5.866, None),
        (-44.16134, 0.71, (1.796, 45.42)),  # 15
        (179.98246, 6.183, (1.91379, 19.31)),
        (-13.95471, 0.7, (2.00001, 28)),
        (175.1874, 0.12, None),
        (35.61909, 3.892, (1.6778, 31.59)),
        (-58.67291, 0.73, (1.80591, 47.41)),  # 20
        (-337.80693, d21, None),
        (-29.8039, 0.75, (1.9248, 35.52)),
        (65.12147, 2.161, (2, 17.11)),
        (-179.08021, d24, None),
        (0.0, 2.111, None),  # 25: stop
        (-223.7513, 3.599, (1.79304, 48.7)),
        (-43.84467, 0.12, None),
        (180.60224, 2.111, (1.78332, 49.67)),
        (-249.99472, 0.948, None),
        (61.25346, 7.261, (1.51, 63.83)),  # 30
        (-47.11201, 0.92, (1.94355, 33.64)),
        (-872.0893, d32, None),
        (844.60059, 3.08, (1.738, 32.33)),
        (-59.18665, 4.322, None),
        (41.48104, 5.44, (1.48749, 70.24)),  # 35
        (-49.507, 0.86, (1.95375, 32.32)),
        (33.85248, 1.342, None),
        (40.17043, 7.5, (1.53775, 74.7)),
        (-26.659, 0.88, (1.8707, 40.73)),
        (-80.58184, 1.244, None),  # 40
        (76.68452, 6.239, (1.58144, 40.75)),
        (-43.96715, 0.2, None),
        (0.0, 1.0, (1.5278, 58.67)),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),  # 45
        (0.0, 10.787, None),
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
