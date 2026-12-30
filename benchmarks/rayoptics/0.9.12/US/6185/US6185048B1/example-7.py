"""Zoom lens, 10 elements, 5.505 to 15.745 mm, f/2.79 to 4.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d10, d11, d17, d19
    1: (0.9695, 6.7009, 4.893, 2.4323, 5.186736),
    2: (4.452, 3.2199, 3.4069, 3.4685, 5.635331),
    3: (6.3793, 1.3, 0.936, 5.37, 6.203698),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.2184, -0.00090556, -2.5457e-05, 1.4387e-06, -9.7103e-08),
}  # fmt: skip


def rows(d5, d10, d11, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (186.5411, 1.2, 1.84666),  # 1
        (39.3312, 3.9807, 1.48749),
        (-56.8902, 0.18, None),
        (14.726, 3.2694, 1.6968),
        (62.121, d5, None),  # 5
        (74.5065, 0.84, 1.7725),
        (5.5423, 2.9761, None),
        (-9.7293, 0.84, 1.48749),
        (11.8229, 1.8, 1.84666),
        (-139.7255, d10, None),  # 10
        (0.0, d11, None),
        (11.6742, 1.9422, 1.58913),
        (-23.09, 0.15, None),
        (8.6783, 2.6167, 1.72916),
        (-12.4135, 0.3, None),  # 15
        (26.9742, 0.7, 1.84666),
        (4.2272, d17, None),
        (9.6808, 1.613, 1.72916),
        (32.9326, d19, None),  # 19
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
