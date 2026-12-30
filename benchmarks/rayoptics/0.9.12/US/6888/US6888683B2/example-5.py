"""Zoom lens, 7 elements, 6.1 to 16 mm, f/2.88 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (14.82, 3.59, 1.42, 1.668355),
    2: (6.24, 4.42, 6.63, 1.661964),
    3: (2.3, 3.53, 13.57, 1.63704),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.42414, 0.000723759, -2.08045e-06, -2.8283e-08, -6.04235e-10),
    8: (3.27853, -0.000689163, -1.61482e-05, 7.84009e-07, -9.00555e-08),
    13: (-4.09797, -8.85731e-06, 4.95899e-06, -1.47591e-07, 1.43418e-09),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (97.811, 1.5, 1.80238),  # 1
        (5.004, 2.07, None),
        (9.524, 2.3, 1.846659),
        (28.731, d4, None),
        (0.0, 0.8, None),  # 5
        (7.333, 1.91, 1.696797),
        (-60.009, 0.69, None),
        (15.085, 2.2, 1.74013),
        (-8.363, 0.9, 1.698947),
        (5.298, d10, None),  # 10
        (56.392, 1.6, 1.48749),
        (-27.331, d12, None),
        (18.0, 1.8, 1.48749),
        (-34.395, 1.5, None),
        (0.0, 3.23, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
