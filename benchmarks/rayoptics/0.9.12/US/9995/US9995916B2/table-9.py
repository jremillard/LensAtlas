"""US9995916B2/table-9: zoom lens, 14 elements, 4.43 to 158.56 mm, f/1.6 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, d7, d14, d17, d19, d22
    1: (4.43, 1.6, 0.607, 27.9, 1.427, 15.839, 11.824),
    2: (27.32, 2.4, 17.712, 10.796, 3.708, 3.408, 21.974),
    3: (158.56, 4.9, 26.4, 2.108, 24.38, 3.283, 1.4263),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-3.4922, 5.6566e-04, -3.1054e-05, 5.6896e-07, -5.3448e-09),
    14: (0.0, 9.9834e-04, -3.6231e-05, 7.063e-07, -7.4087e-09),
    16: (-0.1221, -3.1324e-05, -1.8748e-07, 1.715e-09, -1.7996e-12),
    17: (-0.0212, 8.1301e-05, 5.7579e-08, -1.4894e-09, 1.9041e-11),
    20: (-0.1, -7.1098e-05, -9.5703e-08, -4.8624e-09, 2.9219e-11),
    25: (-19.286, 2.6629e-04, -6.007e-05, 4.062e-06, -2.1126e-08),
    26: (-9.9086, -4.187e-04, -3.9371e-05, 4.7395e-06, -4.4563e-08),
}  # fmt: skip


def rows(d7, d14, d17, d19, d22):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (102.452, 1.0, (2.001, 29.13)),  # 1
        (34.323, 6.332, (1.497, 81.61)),
        (-231.55, 0.15, None),
        (37.522, 4.577, (1.497, 81.61)),
        (651.705, 0.15, None),  # 5
        (39.831, 3.604, (1.83481, 42.72)),
        (163.16, d7, None),
        (66.725, 0.7, (2.001, 29.13)),
        (9.418, 3.056, None),
        (-13.25, 0.5, (1.881, 40.14)),  # 10
        (52.567, 2.513, (1.95906, 17.47)),
        (-12.025, 0.1, None),
        (-9.256, 0.5, (1.85135, 40.1)),
        (-69.006, d14, None),
        (0.0, 0.5, None),  # 15: stop
        (12.352, 4.041, (1.4971, 81.56)),
        (-25.189, d17, None),
        (52.381, 0.7, (1.8042, 46.5)),
        (13.359, d19, None),
        (13.952, 5.027, (1.4971, 81.56)),  # 20
        (-13.077, 0.6, (2.00069, 25.46)),
        (-16.52, d22, None),
        (178.875, 0.5, (2.00069, 25.46)),
        (14.477, 0.218, None),
        (12.079, 1.609, (1.53116, 56.04)),  # 25
        (-32.513, 1.6, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 3.3, None),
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
