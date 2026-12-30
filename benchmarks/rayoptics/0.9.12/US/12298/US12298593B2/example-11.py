"""Zoom lens, 12 elements, 20.5 to 27 mm, f/3.98168 to 4.45032. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.99  # no value depends on it

POSITIONS = {  # d6, d9, d12, d14, d19, d25
    1: (19.4177, 5.8637, 4.0208, 5.4611, 3.5448, 0.9537),
    2: (19.4177, 4.8842, 5.0002, 4.917, 4.0891, 0.9537),
    3: (3.0621, 5.8637, 4.0208, 5.4611, 4.8933, 4.4438),
    4: (3.0622, 4.6753, 5.2088, 4.8304, 5.524, 4.4438),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 8.83674e-06, 1.69121e-08, -7.80852e-13, -2.62893e-14, 2.9153e-16),
    4: (-1.0, 4.63846e-06, -4.54541e-09, 8.68492e-12, -6.95178e-14, 9.9796e-17),
    15: (-1.0, -1.84011e-05, -1.16137e-07, 2.01508e-10, -2.76953e-11, -1.2398e-13),
    16: (0.0, 2.4823e-06, -1.3857e-08, -4.12767e-09, 5.44261e-11, -6.062e-13),
    20: (-1.0, 6.56671e-05, -4.14077e-07, 7.3029e-11, 2.75237e-11, -1.6734e-13),
    22: (0.0, -9.56724e-05, 5.39674e-07, -2.0438e-09, 1.77405e-14, 2.5533e-14),
}  # fmt: skip


def rows(d6, d9, d12, d14, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (109.0633, 2.7, 1.63854),  # 1
        (18.2077, 12.4865, None),
        (495.8681, 2.0, 1.832199),
        (44.2568, 9.5236, None),
        (52.5025, 4.8, 1.903658),  # 5
        (159.6343, d6, None),
        (57.0442, 1.3, 1.903658),
        (30.3255, 4.5545, 1.834),
        (-195.4912, d9, None),
        (34.2035, 4.3182, 1.48749),  # 10
        (-47.4756, 2.2701, 1.784696),
        (111.8345, d12, None),
        (0.0, 3.0, None),
        (0.0, d14, None),
        (47.8005, 3.0298, 1.801),  # 15
        (-89.2527, 1.393, None),
        (147.9048, 1.2, 1.717),
        (18.1175, 5.5049, 1.49782),
        (-21.4691, d19, None),
        (-28.3302, 1.3, 1.800999),  # 20
        (40.6201, 1.9545, None),
        (42.1307, 3.1144, 1.5168),
        (0.0, 19.0966, None),
        (0.0, 1.6, 1.5168),
        (0.0, d25, None),  # 25
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
