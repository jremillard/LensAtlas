"""Projection lens, 15 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d13, d16, d18, d28
    1: (0.4192, 0.5936, 0.1361, 0.1862, 0.493472),
    2: (0.3078, 0.4737, 0.3397, 0.2139, 0.493465),
    3: (0.2154, 0.4223, 0.5364, 0.161, 0.493585),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.6064, 0.01114, -0.02484, 0.06156, -0.03166),
    24: (0.001, -0.04633, 0.01538, -0.02412, 0.005244),
}  # fmt: skip


def rows(d7, d13, d16, d18, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (1.6767, 0.0844, 1.5168),  # 1
        (1.0013, 0.1568, None),
        (1.6662, 0.0708, 1.7725),
        (1.0216, 0.0041, 1.52771),
        (0.9424, 0.4577, None),  # 5
        (-1.4984, 0.0626, 1.48749),
        (3.3574, d7, None),
        (3.9898, 0.2535, 1.804),
        (-3.0397, 0.0238, None),
        (2.3513, 0.3457, 1.8061),  # 10
        (-1.8866, 0.0654, 1.84667),
        (-15.3563, 0.5174, None),
        (0.0, d13, None),
        (4.9818, 0.1416, 1.7725),
        (-0.785, 0.0436, 1.83481),  # 15
        (-2.7325, d16, None),
        (-1.2701, 0.0409, 1.51742),
        (3.7928, d18, None),
        (-1.1501, 0.0517, 1.84667),
        (1.5472, 0.2631, 1.5168),  # 20
        (-1.5472, 0.0363, None),
        (4.7966, 0.3044, 1.79952),
        (-1.54, 0.0312, None),
        (2.4375, 0.0055, 1.52771),
        (2.7045, 0.224, 1.7725),  # 25
        (-8.4942, 0.0272, None),
        (0.0, 0.8719, 1.51633),
        (0.0, d28, None),  # 28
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
print(json.dumps(out))
