"""Zoom lens, 6 elements, 39.77 to 131.501 mm, f/5.1 to 15.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13
    1: (11.6508, 8.003654),
    2: (4.4266, 35.672976),
    3: (0.95, 79.700433),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.9609e-05, 3.3251e-06, -1.4891e-07, 2.6099e-09),
    2: (0.0, 2.2433e-05, 3.7225e-06, -1.412e-07, 2.5915e-09),
    7: (0.0, 0.00029241, -1.7508e-06, 2.753e-07, -3.753e-09),
    8: (0.0, 0.00054319, -9.5221e-06, 7.7241e-08, 6.2262e-11),
    10: (-29920.0, -0.0006509, 9.3598e-06, 5.8021e-10, -8.0907e-10),
    11: (0.0, -0.00020147, 3.3764e-07, 5.1496e-08, -4.8229e-10),
    12: (0.0, -3.9514e-06, -3.2189e-07, 3.4497e-08, -1.1515e-10),
}  # fmt: skip


def rows(d7, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-14.6904, 0.6, 1.788),  # 1
        (-57.7042, 0.2, None),
        (11.2967, 2.7, 1.497),
        (-20.074, 3.9132, None),
        (0.0, 0.6, None),  # 5
        (-96.7994, 0.5347, 1.48749),
        (-43.8506, d7, None),
        (-23.1667, 0.8, 1.7859),
        (-35.7022, 0.5434, None),
        (-391.7831, 4.1279, 1.84666),  # 10
        (-36.0565, 3.8482, None),
        (-9.6199, 1.2, 1.755),
        (-35.3597, d13, None),  # 13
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
