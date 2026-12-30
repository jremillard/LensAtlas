"""Video zoom lens with plastic lenses, 9 elements, 10 to 60 mm, f/2.1 to f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d3, d8, d13, d17, d19
    1: (1.6, 22.11, 7.77, 10.86, -0.00923996),
    2: (15.88, 7.83, 4.11, 14.51, -0.01976021),
    3: (22.85, 0.86, 7.91, 10.72, 0.01987244),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.94e-06, -2.86e-09, -7.88e-12, 2.09e-14),
    10: (0.0, -1.05e-05, -2.38e-07, -2.82e-09, 2.38e-10),
    11: (0.0, 5.87e-05, -1.46e-07, -3.27e-09, 2.77e-10),
    14: (0.0, -2.52e-05, 0.0, 0.0, 0.0),
    16: (0.0, -5.26e-05, 0.0, 0.0, 0.0),
    17: (0.0, 7.17e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d13, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (26.62, 1.71, 1.805),  # 1
        (18.76, 6.86, 1.589),
        (-148.01, d3, None),
        (36.74, 1.14, 1.834),
        (10.27, 3.92, None),  # 5
        (-12.51, 1.14, 1.697),
        (13.86, 3.29, 1.847),
        (-83.08, d8, None),
        (0.0, 0.57, None),
        (14.98, 4.29, 1.589),  # 10
        (-25.69, 5.31, None),
        (-23.71, 1.14, 1.847),
        (43.96, d13, None),
        (17.44, 1.14, 1.586),
        (13.24, 0.97, None),  # 15
        (13.5, 6.43, 1.517),
        (-14.8, d17, None),
        (0.0, 8.29, 1.517),
        (0.0, d19, None),  # 19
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
