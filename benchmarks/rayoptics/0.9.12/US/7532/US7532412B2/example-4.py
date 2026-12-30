"""Zoom lens, 16 elements, 18.6 to 193.5 mm, f/3.6 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d13, d19, d24, d30
    1: (1.84, 22.8, 2.89, 7.35, 37.7893),
    2: (28.89, 11.35, 6.62, 3.62, 52.226381),
    3: (58.33, 2.41, 9.8, 0.45, 61.870852),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-18.563, 1.2877e-05, -7.0611e-08, 6.0212e-10, -2.9916e-12, 7.2459e-15),
    26: (-3.8918, -8.059e-05, 3.2158e-07, -1.1407e-09, 1.7877e-12, -1.0661e-16),
}  # fmt: skip


def rows(d5, d13, d19, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (114.17, 1.4, 1.801),  # 1
        (55.36, 8.69, 1.497),
        (-305.2, 0.12, None),
        (46.72, 5.97, 1.487),
        (132.15, d5, None),  # 5
        (60.37, 1.2, 1.772),
        (13.66, 5.03, None),
        (-72.99, 1.0, 1.883),
        (42.78, 0.15, None),
        (20.76, 4.24, 1.847),  # 10
        (-44.19, 0.72, None),
        (-25.22, 1.0, 1.804),
        (43.35, d13, None),
        (0.0, 1.59, None),
        (31.52, 3.21, 1.487),  # 15
        (-24.1, 0.07, None),
        (24.95, 3.51, 1.497),
        (-19.95, 0.9, 1.805),
        (-76.79, d19, None),
        (-54.18, 1.92, 1.847),  # 20
        (-15.27, 0.8, 1.772),
        (41.45, 5.12, None),
        (-14.22, 1.2, 1.713),
        (-29.64, d24, None),
        (101.23, 6.9, 1.497),  # 25
        (-17.01, 0.1, None),
        (38.39, 6.34, 1.487),
        (-28.69, 0.2, None),
        (-26.11, 1.63, 1.834),
        (-183.51, d30, None),  # 30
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
