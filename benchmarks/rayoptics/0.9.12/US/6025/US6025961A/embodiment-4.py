"""Zoom lens, 6 elements, 3.3 to 9.4 mm, f/1.98 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.16  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (15.308, 0.8, 2.000459),
    2: (5.977, 2.621, 1.999839),
    3: (0.45, 5.698, 1.999351),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.00036037, 6.1222e-05, -9.3657e-06, 9.8907e-07, -2.6007e-08),
    6: (0.0, -0.0014328, 0.00011578, -2.6863e-05, 2.6675e-06, -9.9213e-08),
    12: (0.0, -0.00025302, -0.00051788, 0.00043083, -0.00010673, 9.4595e-06),
    13: (0.0, 0.001601, -0.00094927, 0.00056477, -0.00013114, 1.1264e-05),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (8.328, 0.5, 1.6228),  # 1
        (4.691, 1.314, None),
        (9.715, 0.4, 1.7545),
        (4.322, 1.311, None),
        (13.436, 2.224, 1.84666),  # 5
        (42.562, d6, None),
        (6.027, 1.65, 1.48749),
        (22.029, 0.4, None),
        (0.0, 0.4, None),
        (5.506, 3.745, 1.48749),  # 10
        (-5.158, 0.144, None),
        (-4.419, 2.404, 1.84666),
        (-8.557, d13, None),
        (0.0, 4.2, 1.54426),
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
