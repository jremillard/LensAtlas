"""Zoom lens, 8 elements, 1 to 2.5 mm, f/2.83 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d13, d18
    1: (3.12, 0.4, 0.418112),
    2: (0.66, 1.46, 0.678105),
    3: (0.27, 1.91, 0.795308),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-0.0730444, 0.0111469, 0.0, 0.00036093),
}  # fmt: skip


def rows(d6, d13, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (4.1672, 0.1252, 1.7725),  # 1
        (1.8793, 0.526, None),
        (61.2771, 0.2004, 1.6779),
        (2.4636, 0.0751, None),
        (3.0536, 0.3006, 1.84666),  # 5
        (5.9656, d6, None),
        (0.0, 0.2505, None),
        (1.0229, 0.4008, 1.834),
        (-65.7096, 0.2004, None),
        (-1.6603, 0.1252, 1.80518),  # 10
        (0.9872, 0.1252, None),
        (3.3823, 0.3757, 1.7725),
        (-1.644, d13, None),
        (6.2086, 0.1252, 1.84666),
        (4.5716, 0.4509, 1.48749),  # 15
        (-2.5107, 0.2505, None),
        (0.0, 0.8767, 1.51633),
        (0.0, d18, None),  # 18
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
