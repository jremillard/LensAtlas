"""Zoom projection lens, 14 elements, 21.8 to 31.9 mm, f/1.85 to 2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d10, d16, d24, d30
    1: (6.67, 30.33, 27.87, 1.7, 0.5, 4.848685),
    2: (6.67, 12.57, 24.05, 10.81, 12.98, 4.846057),
    3: (6.67, 4.0, 17.53, 20.29, 18.58, 4.859695),
    4: (6.9, 29.66, 27.87, 1.7, 0.5, 4.851306),
    5: (6.42, 31.06, 27.87, 1.7, 0.5, 4.852923),
    6: (6.9, 3.32, 17.53, 20.29, 18.58, 4.869805),
    7: (6.42, 4.73, 17.53, 20.29, 18.58, 4.86878),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 4.927e-05, -1.468e-07, 3.81e-10, -4.464e-13, 1.105e-16),
    4: (0.0, 4.362e-05, -1.44e-07, 2.205e-10, 2.38e-13, -1.353e-15),
}  # fmt: skip


def rows(d6, d8, d10, d16, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (35.847, 2.32, 1.805),  # 1
        (20.53, 7.06, None),
        (283.819, 3.16, 1.529),
        (41.975, 10.93, None),
        (-25.721, 1.99, 1.487),  # 5
        (-365.063, d6, None),
        (-356.435, 5.46, 1.834),
        (-46.567, d8, None),
        (53.451, 4.3, 1.834),
        (-1350.928, d10, None),  # 10
        (124.166, 5.08, 1.487),
        (-23.86, 1.5, 1.772),
        (-196.907, 2.03, None),
        (-37.103, 2.23, 1.772),
        (-27.752, 0.5, None),  # 15
        (0.0, d16, None),
        (-84.481, 1.1, 1.698),
        (21.035, 6.42, 1.487),
        (-36.463, 2.44, None),
        (-21.176, 1.4, 1.834),  # 20
        (99.485, 6.47, 1.487),
        (-30.133, 0.71, None),
        (163.023, 8.81, 1.496),
        (-29.998, d24, None),
        (83.7, 4.02, 1.805),  # 25
        (-278.349, 1.5, None),
        (0.0, 32.76, 1.516),
        (0.0, 5.0, None),
        (0.0, 21.0, 1.672),
        (0.0, d30, None),  # 30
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
