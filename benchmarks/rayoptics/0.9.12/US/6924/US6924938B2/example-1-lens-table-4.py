"""Zoom lens, 11 elements, 5.9 to 23.601 mm, f/2.79 to 3.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d19, d21
    1: (1.0, 15.853, 1.835, 0.998046),
    2: (1.87, 2.751, 7.225, 0.998062),
    3: (19.269, 1.002, 6.494, 0.997482),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (2.46107, -7.2424e-07, -9.0307e-09, 4.96805e-11, -9.91944e-14),
    12: (0.97492, -0.000221645, 4.93689e-07, -3.04146e-07, 1.17057e-08),
    18: (-1.91564, 4.52271e-05, 2.48651e-06, 4.43265e-08, -2.17094e-09),
}  # fmt: skip


def rows(d5, d10, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (41.101, 1.0, 1.84666),  # 1
        (27.44, 3.306, 1.497),
        (100.995, 0.1, None),
        (26.505, 2.824, 1.72916),
        (70.464, d5, None),  # 5
        (28.455, 0.8, 1.883),
        (6.027, 3.779, None),
        (-15.765, 0.8, 1.5168),
        (8.236, 2.599, 1.8061),
        (1529.601, d10, None),  # 10
        (0.0, 0.1, None),
        (10.421, 1.809, 1.6779),
        (-29.776, 1.516, None),
        (8.644, 0.8, 1.835),
        (4.195, 2.733, 1.6968),  # 15
        (-7.222, 2.126, 1.8061),
        (6.041, 3.461, None),
        (8.57, 2.475, 1.497),
        (-22.851, d19, None),
        (0.0, 1.98, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
