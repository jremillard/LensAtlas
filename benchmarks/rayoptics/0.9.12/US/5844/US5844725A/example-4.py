"""Zoom lens, 8 elements, 28.95 to 68.1 mm, f/5.7 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (11.76, 6.510255),
    2: (5.88, 22.754772),
    3: (2.37, 45.550771),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.0001428, 1.062e-06, 0.0, 0.0),
    11: (0.0, 5.096e-05, -4.7e-08, 6.049e-09, 1.209e-11),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (67.65, 1.5, 1.6727),  # 1
        (191.92, 1.54, None),
        (-15.88, 1.3, 1.6691),
        (53.28, 1.43, None),
        (37.34, 2.91, 1.51633),  # 5
        (-18.6, 1.04, None),
        (51.78, 0.89, 1.80518),
        (21.55, 3.48, 1.51633),
        (-13.11, 0.7, None),
        (0.0, d10, None),  # 10
        (-37.33, 3.91, 1.62004),
        (-13.01, 1.44, None),
        (-11.01, 1.2, 1.6691),
        (-18.62, 2.2, None),
        (-12.65, 1.3, 1.7725),  # 15
        (-142.63, d16, None),  # 16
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
