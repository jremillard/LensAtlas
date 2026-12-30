"""Endoscope objective, 10 elements, 1.442 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 8
EPD = 0.071  # no value depends on it

POSITIONS = {  # d5, d10, d22
    1: (0.21, 0.72, 0.018045),
    2: (0.68, 0.25, 0.015783),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.803790546, 0.000754607261, 0.000560340795, -0.000185655955),
    2: (-0.113771745, 0.00251411174, -0.000725176861, 0.00459260377),
}  # fmt: skip


def rows(d5, d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (2.9142, 0.4, 1.81078),  # 1
        (1.0606, 0.84, None),
        (-18.377, 0.5, 2.01169),
        (2.634, 1.2, 1.85504),
        (-8.532, d5, None),  # 5
        (0.0, 0.3, 1.523),
        (0.0, 0.03, None),
        (0.0, 0.11, None),
        (0.0, 0.35, 1.65425),
        (-35.645, d10, None),  # 10
        (0.0, 0.4, 2.01169),
        (9.972, 0.78, 1.80642),
        (-3.375, 0.08, None),
        (24.688, 0.9, 1.73234),
        (-2.782, 0.53, 1.93429),  # 15
        (-5.625, 1.2453, None),
        (3.375, 1.3, 1.73234),
        (-3.375, 0.35, 2.01169),
        (8.042, 0.856, None),
        (0.0, 0.5, 1.51825),  # 20
        (0.0, 0.4, 1.507),
        (0.0, d22, None),  # 22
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
