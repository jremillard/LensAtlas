"""Zoom lens, 10 elements, 11.8 to 29.6 mm, f/2.8 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.59  # no value depends on it

POSITIONS = {  # d7, d15, d19
    1: (9.221, 5.192, 2.638),
    2: (0.85, 3.706, 12.496),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (59.637026, -0.0004829, 0.0001483, 4.264e-05, -3.796e-05, 1.157e-05, -1.897e-06, 1.777e-07, -8.98e-09, 1.905e-10),
    5: (-40.15146, 0.002249, -0.0001252, 4.035e-05, -2.639e-05, 8.3e-06, -1.392e-06, 1.314e-07, -6.627e-09, 1.392e-10),
    8: (0.2781084, 9.063e-05, 2.678e-05, -1.37e-05, 1.171e-06, -6.986e-08, 0.0, 0.0, 0.0, 0.0),
    9: (-99.0, 0.001113, -4.196e-06, -2.184e-06, -1.316e-06, 6.189e-08, 0.0, 0.0, 0.0, 0.0),
    10: (99.000001, 0.0005536, 1.31e-05, -0.0001526, -2.008e-05, 2.7e-05, -7.109e-06, 8.916e-07, -5.658e-08, 1.473e-09),
    11: (99.0, 0.002191, -0.000268, -0.000463, 8.244e-05, 1.609e-05, -7.556e-06, 1.098e-06, -7.394e-08, 1.967e-09),
    14: (99.0, 0.007573, -0.002404, 0.0006382, -0.0003669, 0.0001298, -2.516e-05, 2.676e-06, -1.441e-07, 3.016e-09),
    15: (-4.926851, 0.004857, -0.001829, 0.0009041, -0.0005005, 0.0001687, -3.369e-05, 3.954e-06, -2.53e-07, 6.859e-09),
    16: (-0.490063, 0.004833, -0.00107, 0.00179, -0.001282, 0.0005315, -0.0001366, 2.159e-05, -1.923e-06, 7.392e-08),
    17: (-70.2403, -0.02077, 0.01326, -0.00522, 0.00179, -0.0005855, 0.000152, -2.562e-05, 2.412e-06, -9.617e-08),
    18: (-76.18155, -0.03727, 0.01414, -0.005002, 0.00238, -0.001335, 0.0004929, -0.0001031, 1.133e-05, -5.126e-07),
    19: (-99.0, 9.933e-05, -0.007373, 0.005791, -0.002499, 0.0005979, -6.848e-05, 5.693e-07, 6.229e-07, -4.214e-08),
}  # fmt: skip


def rows(d7, d15, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.6, 1.717),  # 1
        (0.0, 3.6, 1.717),
        (0.0, 2.5, None),
        (-31.793, 0.62, 1.544),
        (11.985, 0.22, None),  # 5
        (7.385, 0.92, 1.846),
        (8.527, d7, None),
        (5.61157, 1.88, 1.497),
        (-28.71067, 0.65, None),
        (34.03522, 0.738, 1.544),  # 10
        (134.0272, 0.686, None),
        (-11.1584, 0.58, 1.846),
        (-76.52858, 0.287, None),
        (-56.82152, 1.088, 1.535),
        (-7.54499, d15, None),  # 15
        (-12.58473, 1.42, 1.66),
        (-7.361, 0.52, None),
        (-11.08049, 0.72, 1.535),
        (7.56842, d19, None),
        (0.0, 0.21, 1.516),  # 20
        (0.0, 0.652, None),  # 21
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
