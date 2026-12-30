"""Zoom lens, 7 elements, 3.7 to 11.1 mm, f/2.8 to 4.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.19  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (14.094, 3.532, 0.6, 0.719892),
    2: (4.624, 4.546, 1.854, 0.717023),
    3: (0.758, 9.953, 1.737, 0.667055),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.952656, 0.00087594, 4.2505e-05, -1.9104e-06, 1.0896e-07, 0.0),
    6: (0.2926, -0.0026982, -0.00011629, -8.91545e-06, 9.4521e-06, -1.7799e-06),
    12: (-5.5109, 0.00022605, 0.00013383, -2.5198e-05, 2.4106e-06, -9.1614e-08),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (15.437, 0.6, 1.77377),  # 1
        (4.065, 2.427, None),
        (6.638, 1.7, 1.84666),
        (9.175, d4, None),
        (0.0, 0.641, None),  # 5
        (5.996, 1.6, 1.58913),
        (-7.178, 0.1, None),
        (15.198, 1.405, 1.6516),
        (-3.484, 0.801, 1.8042),
        (-3.02, 0.6, 1.59551),  # 10
        (3.194, d11, None),
        (9.016, 1.5, 1.48749),
        (-16.883, d13, None),
        (0.0, 1.7, 1.5168),
        (0.0, d15, None),  # 15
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
