"""Zoom lens, 7 elements, 29.04 to 53.94 mm, f/4.63 to 7.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (7.29, 9.842243),
    2: (2.94, 32.953613),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.57399398, 0.0001162471, 2.126008e-06, -5.925495e-08, -8.3258276e-10),
    2: (0.001012, 0.00043120367, 5.0791643e-06, 8.0363946e-08, -1.9229663e-09),
    9: (-0.1092618, 0.00020231963, 2.9339466e-06, -2.2676329e-08, 7.3768857e-10),
    10: (0.000653, 3.4988155e-05, 5.3467995e-07, -5.4252425e-09, 1.8383392e-10),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-20.76, 1.42, 1.73077),  # 1
        (479.505, 1.5, None),
        (44.189, 1.1, 1.66998),
        (19.74, 2.51, 1.48749),
        (-31.313, 0.13, None),  # 5
        (49.995, 3.02, 1.48749),
        (-9.455, 0.6, None),
        (0.0, d8, None),
        (-47.778, 1.8, 1.4902),
        (-122.278, 0.4, None),  # 10
        (-119.69, 1.85, 1.71736),
        (-35.548, 3.33, None),
        (-7.468, 1.31, 1.80235),
        (-23.811, d14, None),  # 14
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
