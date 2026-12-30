"""Zoom lens, 5 elements, 4.6 to 8.7 mm, f/4.1 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (4.91, 3.21, 0.5194329),
    2: (1.4, 6.72, 0.4688933),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.00279, -0.000563, 3.1e-05, -1.46e-06, 8.93e-08),
    2: (0.0, 0.0027, -0.000207, -0.00028, 7.01e-06, 0.0),
    3: (0.0, 0.000339, -0.00184, 4.13e-05, 8.14e-05, -8.7e-06),
    4: (0.0, -0.0024, -0.0029, 0.000593, 9.05e-06, -6.14e-06),
    6: (0.0, -0.0137, -0.00381, -0.000352, -0.00074, 0.0),
    7: (0.0, 0.02, -0.00613, 0.000612, -0.000234, 0.0),
    9: (0.0, -0.013, 0.00546, 0.000124, -0.000409, 0.0),
    10: (0.0, -0.00268, 9.66e-05, 2.6e-05, -5.28e-07, 0.0),
    11: (0.0, -0.000479, -0.000592, 0.000103, -2.7e-06, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (85.117, 0.8, 1.53048),  # 1
        (2.71, 0.92, None),
        (5.019, 0.94, 1.5834),
        (9.119, d4, None),
        (0.0, 0.2, None),  # 5
        (3.298, 1.68, 1.53048),
        (-2.242, 0.2, None),
        (-7.837, 1.38, 1.5834),
        (2.526, d9, None),
        (7.66, 1.36, 1.53048),  # 10
        (68.988, 1.1, None),
        (0.0, 0.3, 1.5168),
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
print(json.dumps(out))
