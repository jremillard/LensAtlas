"""Zoom lens, 4 elements, 6.001 to 17.943 mm, f/3.08 to 5.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9
    1: (14.3857, 9.238),
    2: (4.7841, 14.0573),
    3: (1.6, 18.8752),
}

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.00013164, 0.0),
    2: (0.0, -0.00053057, 3.3686e-05),
    3: (0.0, -0.00075233, 2.8971e-05),
    4: (0.0, -0.00051461, 1.211e-05),
    6: (0.0, -0.00041026, -5.9764e-05),
    7: (0.0, 0.0027551, 4.706e-05),
    8: (0.0, 0.01163, -3.4684e-05),
    9: (0.0, 0.0076508, 0.00012631),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-33.6563, 1.0, 1.7432),  # 1
        (6.2347, 1.4796, None),
        (8.8272, 1.6011, 1.82114),
        (18.7944, d4, None),
        (0.0, -0.5, None),  # 5
        (4.6767, 2.0886, 1.497),
        (-6.7262, 0.7069, None),
        (-3.9732, 1.4401, 1.58393),
        (-9.3454, d9, None),
        (0.0, 0.96, 1.54771),  # 10
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),  # 13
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
