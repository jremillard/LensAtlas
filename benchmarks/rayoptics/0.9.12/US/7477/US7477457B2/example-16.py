"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.08 to 4.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.25  # no value depends on it

POSITIONS = {  # d3, d9, d12, d15, d17
    1: (0.74, 10.94, 0.16, 2.75, 2.7),
    2: (1.0, 3.05, 0.57, 9.3, 3.0),
    3: (13.34, 0.89, 0.55, 9.26, 2.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.00012197, -1.08084e-06, -1.146e-08, 1.97222e-10),
    5: (0.0, 0.000175555, 2.16172e-05, -8.70023e-07, 1.24313e-08),
    9: (410.383, -0.000279644, 4.80703e-06, -2.06609e-07, 0.0),
    11: (0.0, -0.000872572, 1.99478e-05, -4.51334e-06, 5.24324e-07),
    12: (0.0, 0.000550797, 2.74834e-05, -6.5219e-06, 7.69571e-07),
    16: (0.0, 1.78974e-05, 7.85039e-06, -2.65852e-07, 4.28825e-09),
}  # fmt: skip


def rows(d3, d9, d12, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (21.193, 0.81, 1.94595),  # 1
        (15.192, 3.09, 1.83481),
        (81.748, d3, None),
        (-603.712, 0.82, 1.883),
        (5.982, 2.78, None),  # 5
        (-237.176, 1.71, 2.10227),
        (-18.101, 0.09, None),
        (-15.997, 0.8, 1.883),
        (-168.381, d9, None),
        (0.0, 0.1, None),  # 10
        (5.812, 2.7, 1.58913),
        (-10.295, d12, None),
        (5.387, 1.54, 1.59201),
        (19.283, 0.8, 2.00069),
        (3.554, d15, None),  # 15
        (24.991, 2.07, 1.7433),
        (-19.483, d17, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.35, None),  # 21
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
