"""Zoom lens, 5 elements, 5.3 to 13.3 mm, f/3.4 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (7.315, 1.3, 0.5258152),
    2: (3.051, 4.447, 0.5000647),
    3: (0.5, 9.206, 0.416754),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.00265, -0.000129, -2.61e-08, 5.96e-08, 5.49e-10),
    2: (0.0, 0.00053, 0.000494, 6.15e-06, -8.2e-06, 3.51e-07),
    3: (0.0, -0.00322, 0.000665, -7.59e-05, 4.56e-06, -9.04e-08),
    4: (0.0, -0.00222, 0.000162, -3.29e-05, 4e-06, -8.53e-08),
    6: (0.0, -0.0042, -0.000838, 4.93e-05, -7.82e-05, 3.13e-06),
    7: (0.0, 0.00973, 0.00103, -0.0015, 0.000355, -2.9e-05),
    8: (0.0, 0.00284, 0.00325, -0.00208, 0.000492, -3.47e-05),
    9: (0.0, -0.000156, 0.00214, -0.000462, 7.05e-05, -2.23e-06),
    10: (0.0, 0.000884, 2.71e-06, 2.88e-06, -3.71e-07, 1.77e-08),
    11: (0.0, 0.00414, -0.000493, 0.000137, -1.5e-05, 6.63e-07),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-37.132, 0.8, 1.53048),  # 1
        (3.958, 1.051, None),
        (5.333, 1.799, 1.5834),
        (10.041, d4, None),
        (0.0, 0.1, None),  # 5
        (4.005, 2.122, 1.53048),
        (-3.023, 0.1, None),
        (-5.949, 1.61, 1.5834),
        (5.002, d9, None),
        (5.914, 2.955, 1.53048),  # 10
        (7.328, 2.758, None),
        (0.0, 0.5, 1.5168),
        (0.0, d13, None),  # 13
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
