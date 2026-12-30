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
    1: (0.91, 23.39, 8.88, 9.93, 0.038291),
    2: (15.98, 8.32, 5.32, 13.49, 0.06040421),
    3: (23.45, 0.86, 9.17, 9.64, 0.09192412),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.46e-06, -4.04e-09, 4.99e-12, -9.2e-15),
    10: (0.0, -1.14e-05, -3.19e-07, 4.4e-09, 2.38e-10),
    11: (0.0, 6.03e-05, -1.47e-07, 2.22e-09, 3.17e-10),
    14: (0.0, -8.74e-06, 0.0, 0.0, 0.0),
    16: (0.0, -6.97e-05, 0.0, 0.0, 0.0),
    17: (0.0, 0.000106, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d13, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (27.61, 1.71, 1.805),  # 1
        (19.45, 6.86, 1.589),
        (-153.09, d3, None),
        (33.16, 1.14, 1.834),
        (10.68, 3.92, None),  # 5
        (-13.1, 1.14, 1.697),
        (14.09, 3.29, 1.847),
        (-106.24, d8, None),
        (0.0, 0.57, None),
        (14.31, 4.29, 1.589),  # 10
        (-26.27, 5.35, None),
        (-23.19, 1.14, 1.847),
        (35.08, d13, None),
        (13.56, 1.14, 1.689),
        (10.51, 0.14, None),  # 15
        (10.35, 6.43, 1.492),
        (-15.26, d17, None),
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
