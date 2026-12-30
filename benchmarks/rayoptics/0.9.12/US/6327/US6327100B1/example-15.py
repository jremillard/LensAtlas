"""Zoom lens, 10 elements, 38.9 to 195.689 mm, f/4.534 to 15.782. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d14, d20
    1: (2.0, 1.30395, 8.39794, 7.128),
    2: (4.74993, 0.7245, 6.77987, 19.361),
    3: (18.9016, 5.9997, 0.4777, 52.905),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.7646e-05, -6.0389e-07, 7.3423e-09, -2.084e-10),
    4: (0.0, -4.6115e-05, -4.0388e-07, 4.7911e-09, -1.0123e-10),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    8: (0.0, -8.1613e-05, -4.1056e-07, 3.373e-08, -1.1601e-09),
    12: (0.0, 0.00017833, 6.3902e-06, -2.5179e-07, 1.4001e-08),
    14: (0.0, -4.0596e-05, -2.6173e-06, 3.9432e-08, -2.9819e-09),
    15: (0.0, 0.00044633, 9.7579e-07, -2.8289e-08, 5.0637e-10),
    18: (0.0, 0.00010316, 2.8356e-08, -1.0128e-08, 4.1695e-11),
}  # fmt: skip


def rows(d4, d9, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (16.3446, 2.5556, 1.497),  # 1
        (-22.486, 0.1, None),
        (-20.6652, 1.0, 1.79952),
        (-564.8973, d4, None),
        (-33.0967, 0.7359, 1.497),  # 5
        (36.8748, 1.2417, None),
        (0.0, 0.6, None),
        (19.2468, 1.138, 1.68893),
        (-44.8913, d9, None),
        (-30.9069, 0.4, 1.7859),  # 10
        (7.6437, 2.5, 1.48749),
        (-14.2605, 1.4109, None),
        (-67.028, 3.0, 1.497),
        (-8.525, d14, None),
        (-9.2654, 0.7, 1.7725),  # 15
        (46.6477, 0.1, None),
        (42.131, 3.4847, 1.69895),
        (-18.5243, 3.6777, None),
        (-10.3352, 0.77, 1.7725),
        (-33.1778, d20, None),  # 20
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
