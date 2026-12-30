"""Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (198.348669, -1.03625e-07, 4.79375e-11, 5.65819e-15, 6.60449e-18),
    16: (-1000.0, 3.17395e-07, 2.42825e-11, 2.77963e-14, 4.71735e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (263.71173, 13.18, 1.6968),  # 1
    (1494.08116, 0.1, None),
    (197.25859, 2.8, 1.61293),
    (62.39665, 19.93, None),
    (300.34894, 2.8, 1.63854),  # 5
    (69.80455, 95.0, None),
    (538.93483, 10.26, 1.80518),
    (-136.51341, 13.07, None),
    (0.0, 61.57, None),
    (-60.56141, 2.8, 1.80518),  # 10
    (144.95228, 22.89, 1.713),
    (-58.72942, 0.1, None),
    (128.05226, 18.96, 1.6779),
    (-152.72486, 0.1, None),
    (-729.88175, 3.0, 1.5254),  # 15
    (-8848.89019, 20.0, None),
    (0.0, 71.0, 1.5168),
    (0.0, 16.4853, None),  # 18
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
