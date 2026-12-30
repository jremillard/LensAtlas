"""Zoom lens, 8 elements, 38.9 to 131 mm, f/6.53 to 15.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d16
    1: (2.0, 8.77488, 7.560166),
    2: (5.8433, 4.47604, 23.193246),
    3: (9.05851, 0.95, 55.880476),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.487e-06, -2.0397e-07, 8.3341e-09, -1.1247e-10),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    10: (0.0, 4.3243e-05, -3.0233e-07, -1.8616e-07, 5.7028e-10),
    11: (0.0, 0.00015118, -2.1174e-06, 1.2755e-07, -1.5496e-09),
    15: (0.0, 3.2692e-05, 8.1875e-07, -7.7102e-09, 1.0063e-10),
}  # fmt: skip


def rows(d4, d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (9.7618, 2.0, 1.48749),  # 1
        (-47.7516, 0.1, None),
        (-50.0335, 1.0, 1.8044),
        (65.7939, d4, None),
        (-20.6074, 1.1384, 1.788),  # 5
        (-61.5927, 0.9345, None),
        (0.0, 0.6, None),
        (17.5315, 1.0261, 1.7859),
        (7.2494, 3.5035, 1.57099),
        (-16.5811, d10, None),  # 10
        (-7.7031, 0.75, 1.7725),
        (-45.3636, 0.0, None),
        (-45.3636, 3.88, 1.72825),
        (-13.319, 0.45, None),
        (-11.4317, 1.5, 1.7725),  # 15
        (-27.9273, d16, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
