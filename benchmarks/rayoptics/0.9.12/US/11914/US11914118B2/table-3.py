"""Zoom lens, 7 elements, 11.4 to 27.6 mm, f/3.1 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.57  # no value depends on it

POSITIONS = {  # d7, d13, d17
    1: (8.855, 3.7915, 2.9389),
    2: (0.75, 2.5754, 12.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (0.0, -0.0001903, -3.512e-05, 1.259e-07, 4.304e-08, 6.802e-09, 0.0, 0.0, 0.0, 0.0),
    5: (-0.6616868, 0.0001232, -5.081e-05, -3.195e-06, 2.194e-07, 2.143e-08, 0.0, 0.0, 0.0, 0.0),
    6: (0.24905783, -0.0006981, -3.104e-05, 2.531e-06, 2.325e-07, -1.693e-08, 0.0, 0.0, 0.0, 0.0),
    7: (0.38059083, -0.0009117, -5.868e-06, 2.543e-06, 4.493e-07, -3.921e-08, -7.489e-10, 0.0, 0.0, 0.0),
    8: (-0.0703386, -0.0005374, -1.695e-05, -2.759e-06, 3.102e-08, -3.168e-09, 0.0, 0.0, 0.0, 0.0),
    9: (-72.936829, -0.0006811, 1.298e-05, 3.893e-08, -2.454e-07, 1.557e-08, 0.0, 0.0, 0.0, 0.0),
    10: (21.7557777, -0.0007081, -4.001e-05, 3.989e-06, 2.069e-06, -1.975e-07, 0.0, 0.0, 0.0, 0.0),
    11: (-4.7292087, 2.333e-05, -9.308e-05, 2.936e-06, 2.576e-06, -1.94e-07, 0.0, 0.0, 0.0, 0.0),
    12: (-6.2234119, 0.00129, 1.809e-05, -6.27e-06, -5.824e-07, 2.624e-07, 0.0, 0.0, 0.0, 0.0),
    13: (-92.999017, 0.002321, 9.815e-05, 9.063e-06, -5.634e-06, 7.127e-07, 1.184e-08, 0.0, 0.0, 0.0),
    14: (-23.45726, -0.0001681, 0.001416, -0.001777, 0.001567, -0.0008757, 0.0003049, -6.421e-05, 7.48e-06, -3.693e-07),
    15: (-13.039021, -0.004631, 0.005074, -0.006546, 0.00519, -0.002533, 0.0007665, -0.0001398, 1.403e-05, -5.935e-07),
    16: (-73.31389, -0.02718, 0.01634, -0.01685, 0.01266, -0.006135, 0.001882, -0.0003512, 3.627e-05, -1.586e-06),
    17: (-9.2589979, -0.01172, 0.004363, -0.003842, 0.00263, -0.001125, 0.0003002, -4.844e-05, 4.314e-06, -1.625e-07),
}  # fmt: skip


def rows(d7, d13, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.5, 1.717),  # 1
        (0.0, 2.5, 1.717),
        (0.0, 1.8, None),
        (-37.7569, 0.7, 1.544),
        (9.3967, 0.058, None),  # 5
        (8.844, 0.95, 1.651),
        (13.0325, d7, None),
        (5.4635, 1.85, 1.497),
        (-25.4456, 1.3504, None),
        (88.6058, 1.2376, 1.544),  # 10
        (-7.8311, 0.0977, None),
        (-7.9656, 1.35, 1.635),
        (-56.4491, d13, None),
        (-9.1411, 2.05, 1.651),
        (-5.9525, 0.4597, None),  # 15
        (-8.4819, 1.1572, 1.544),
        (11.7052, d17, None),
        (0.0, 0.11, 1.516),
        (0.0, 0.5944, None),  # 19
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
print(json.dumps(out))
