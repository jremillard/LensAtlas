"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.14 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d13, d16, d18
    1: (0.73, 10.7, 0.29, 2.76, 2.86),
    2: (4.26, 3.25, 0.58, 7.98, 3.05),
    3: (13.29, 0.68, 0.46, 9.63, 2.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000220322, -8.0541e-06, 1.50663e-07, -1.08544e-09),
    6: (0.0, 0.000119766, 2.71353e-05, -1.79261e-06, 2.50985e-08),
    10: (4.763, -0.000260503, -1.2305e-06, 2.35967e-08, 0.0),
    12: (0.0, -0.000980569, 1.94848e-05, -5.98539e-06, 6.24092e-07),
    13: (0.0, 0.000574317, 3.99276e-05, -1.14945e-05, 1.22736e-06),
    17: (0.0, 8.72792e-07, 1.10477e-05, -3.5888e-07, 5.71191e-09),
}  # fmt: skip


def rows(d4, d10, d13, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (24.005, 0.8, 1.92286),  # 1
        (15.73, 0.18, None),
        (16.798, 3.12, 1.883),
        (320.063, d4, None),
        (-63.961, 0.8, 1.83481),  # 5
        (5.769, 2.79, None),
        (-110.876, 1.74, 1.94595),
        (-15.935, 0.08, None),
        (-14.478, 0.68, 1.83481),
        (-43.168, d10, None),  # 10
        (0.0, 0.1, None),
        (5.627, 2.7, 1.58913),
        (-9.958, d13, None),
        (6.057, 1.36, 1.59201),
        (18.994, 0.8, 2.00069),  # 15
        (3.702, d16, None),
        (16.931, 2.07, 1.7433),
        (-33.088, d18, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 22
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
