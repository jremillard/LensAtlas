"""Zoom projection lens, 13 elements, 15.91 to 30.86 mm, f/2.29 to 3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d11, d21, d25
    1: (1.32, 25.6, 34.03, 0.4980308),
    2: (5.13, 9.23, 46.6, 0.4913168),
    3: (1.06, 1.07, 58.83, 0.4887583),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-28.2344, 4.1553e-05, -7.75455e-08, 2.93961e-10, -1.58232e-13, -3.18804e-16),
    16: (-49.9934, 1.55112e-05, 7.76853e-08, -9.69929e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (200.403, 2.5, 1.48749),  # 1
        (-276.62, d2, None),
        (72.176, 2.0, 1.81474),
        (13.62, 5.07, None),
        (-62.119, 1.83, 1.7859),  # 5
        (24.295, 4.85, 1.78472),
        (-45.651, 3.92, None),
        (-14.095, 4.88, 1.8042),
        (-32.213, 0.2, None),
        (412.742, 2.69, 1.8042),  # 10
        (-59.136, d11, None),
        (26.966, 5.71, 1.497),
        (-57.924, 8.64, None),
        (-24.335, 1.01, 1.7433),
        (38.108, 3.75, 1.6097),  # 15
        (-76.282, 0.2, None),
        (43.109, 7.76, 1.497),
        (-22.646, 4.1, None),
        (499.661, 1.21, 1.8042),
        (20.561, 7.91, 1.48749),  # 20
        (-37.626, d21, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.63, None),
        (0.0, 3.0, 1.48745),
        (0.0, d25, None),  # 25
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
