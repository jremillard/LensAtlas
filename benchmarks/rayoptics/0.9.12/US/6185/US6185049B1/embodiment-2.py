"""Zoom lens, 5 elements, 23.2 to 65.8 mm, f/5.65 to 9.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (1.3, 6.11, 9.092783),
    2: (5.28, 2.73, 24.093446),
    3: (7.5, 1.16, 39.047981),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -0.000610573, -1.62954e-05, 9.31807e-07, -1.93524e-07, 5.70399e-09),
    9: (0.0, 0.000185627, -1.3566e-05, -4.6436e-07, 1.25505e-08, -7.65374e-10),
    10: (0.4022, 0.000305796, -1.603e-05, 7.67961e-07, -2.06933e-08, 2.98322e-10),
    11: (0.0, -0.000335945, 2.68683e-06, -8.29663e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-24.487, 0.9, 1.789039),  # 1
        (-64.858, 0.1, None),
        (13.264, 2.19, 1.54937),
        (-67.322, d4, None),
        (0.0, 0.3, None),  # 5
        (-11.233, 2.35, 1.48749),
        (-22.177, 1.7, None),
        (109.718, 3.35, 1.48749),
        (-6.982, d9, None),
        (-8.35, 1.0, 1.490959),  # 10
        (20.059, d11, None),  # 11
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
