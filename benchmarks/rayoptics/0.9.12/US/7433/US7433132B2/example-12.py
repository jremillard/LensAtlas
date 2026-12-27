"""US7433132B2/example-12: zoom lens, 9 elements, 6.68 to 45.16 mm, f/3.36 to 5.08. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d3, d8, d14, d16
    1: (6.68, 3.36, 0.3, 12.85, 3.3, 5.39),
    2: (16.98, 4.91, 5.32, 7.83, 12.5, 4.14),
    3: (45.16, 5.08, 11.9, 1.78, 13.6, 3.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-14.625, 1.26268e-05, 2.89083e-09, -5.21489e-10, 3.54481e-12),
    4: (-123.195, -1.13231e-05, -1.61794e-06, 2.27459e-07, -3.24892e-09),
    5: (4.125, 8.01581e-05, -1.19119e-05, 1.8016e-07, 1.16109e-08),
    10: (-2.714, 1.47977e-03, -2.7813e-05, 4.58287e-07, -4.11026e-09),
    11: (7.374, 5.6061e-04, 1.44138e-08, 5.31566e-07, 4.29532e-09),
    15: (0.183, 4.69985e-05, 8.18509e-06, -4.46999e-07, 8.5167e-09),
    16: (0.183, -4.69985e-05, -8.18509e-06, 4.46999e-07, -8.5167e-09),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.182, 0.9, (1.94595, 17.98)),  # 1
        (14.569, 3.48, (1.59201, 67.07)),
        (-52.115, d3, None),
        (-34.097, 0.7, (1.8061, 40.92)),
        (14.105, 2.22, None),  # 5
        (-13.219, 0.6, (1.883, 40.76)),
        (10.602, 1.93, (1.94595, 17.98)),
        (0.0, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (5.288, 2.43, (1.497, 81.54)),  # 10
        (-17.296, 0.1, None),
        (7.329, 2.0, (1.762, 40.1)),
        (0.0, 0.41, (1.71736, 29.52)),
        (3.564, d14, None),
        (22.281, 2.44, (1.58313, 59.38)),  # 15
        (-22.281, d16, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 1.2, None),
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
