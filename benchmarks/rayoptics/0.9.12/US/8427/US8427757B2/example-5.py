"""Zoom lens, 13 elements, 5.1 to 48.87 mm, f/3.87 to 6.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.25  # no value depends on it

POSITIONS = {  # d8, d13, d16, d19, d22
    1: (1.0, 14.97, 7.13, 4.1, 5.4),
    2: (9.5, 6.47, 3.12, 8.12, 5.39),
    3: (15.49, 0.48, 2.64, 8.53, 5.46),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 1.67654e-09, 6.17353e-08, 2.62787e-10),
    6: (0.0, -5.16768e-06, -3.96354e-08, 5.48982e-10),
    7: (0.0, -1.88077e-05, -1.66305e-07, -1.97775e-11),
    9: (-0.069, 0.000927949, 1.89285e-05, -1.11075e-06),
    10: (0.0, -0.000145359, 3.54873e-05, -1.39886e-06),
    14: (1.878, -0.000416168, -1.07836e-05, 1.49279e-07),
    15: (11.259, 1.79543e-05, -7.76624e-06, 4.49549e-07),
    17: (-2.122, -0.00020534, 2.36881e-08, 2.64529e-07),
}  # fmt: skip


def rows(d8, d13, d16, d19, d22):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (98.339, 0.3, 2.00069),  # 1
        (14.668, 2.4, None),
        (0.0, 12.0, 1.90366),
        (0.0, 0.21, None),
        (442.709, 1.66, 1.7432),  # 5
        (-24.005, 0.2, None),
        (15.589, 2.82, 1.497),
        (-38.264, d8, None),
        (-8.027, 0.3, 1.902),
        (9.214, 0.5, None),  # 10
        (15.694, 2.11, 1.94595),
        (-7.437, 0.3, 1.883),
        (17.189, d13, None),
        (9.826, 1.6, 1.61881),
        (-84.216, 0.2, None),  # 15
        (0.0, d16, None),
        (14.854, 3.21, 1.497),
        (-5.742, 0.3, 1.85026),
        (-9.004, d19, None),
        (39077.058, 0.3, 2.00069),  # 20
        (4.115, 2.7, 1.51633),
        (3241.397, d22, None),
        (186514.225, 0.3, 1.788),
        (16.119, 2.47, 2.00178),
        (-15.06, 0.2, None),  # 25
        (0.0, 0.5, 1.5488),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.37, None),  # 29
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
