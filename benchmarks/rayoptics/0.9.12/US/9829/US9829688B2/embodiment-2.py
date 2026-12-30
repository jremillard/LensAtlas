"""Zoom lens, 6 elements, 3.99 to 11.26 mm, f/3 to 6.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

POSITIONS = {  # d4, d6, d13, d15
    1: (0.9162, 11.3476, 0.9026, 5.551),
    2: (1.4108, 5.8048, 7.9812, 3.523),
    3: (1.6509, 0.9839, 14.4037, 1.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000365693, -2.1566e-05, 3.69722e-06, -1.6974e-07),
    9: (0.0, -0.00089129, -9.8902e-05, 1.03991e-05, -8.0881e-07),
    10: (0.0, 0.000587821, -0.0001279, 1.59952e-05, -1.1136e-06),
    14: (0.0, -0.00013446, -0.00011594, 3.0487e-06, -7.4868e-07),
    15: (0.0, 7.98624e-05, -5.1487e-05, -7.3157e-06, -5.7882e-08),
}  # fmt: skip


def rows(d4, d6, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-11.617, 0.3, 1.883),  # 1
        (6.969, 0.651, None),
        (0.0, 4.2, 1.8348),
        (0.0, d4, None),
        (-20.254, 0.93, 1.7144),  # 5
        (-7.945, d6, None),
        (0.0, 0.0, None),
        (0.0, 0.751, None),
        (5.704, 3.491, 1.4875),
        (-8.075, 0.115, None),  # 10
        (6.347, 2.263, 1.497),
        (-22.216, 0.436, 1.9036),
        (4.195, d13, None),
        (17.26, 1.596, 1.5253),
        (-10.973, d15, None),  # 15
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
