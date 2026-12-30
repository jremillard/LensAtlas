"""Camera lens, 5 elements, 4.1 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-10.6, 0.0, 0.0613, 0.0, -0.0807, 0.0, 0.0618, 0.0, -0.0332, 0.0, 0.0),
    2: (-10.0, 0.0, -0.038, 0.0, 0.0957, 0.0, -0.131, 0.0, 0.045, 0.0, 0.0),
    4: (10.0, 0.0, -0.0237, 0.0, 0.0615, 0.0, -0.0903, 0.0, -0.00512, 0.0, 0.0),
    5: (9.3, 0.0, -0.19, 0.0, 0.167, 0.0, -0.0984, 0.0, 0.00736, 0.0, 0.0),
    6: (0.195, 0.0, -0.156, 0.0, 0.0837, 0.0, 0.114, 0.0, -0.0838, 0.0, 0.0),
    7: (1.35, 0.0278, -0.0789, -0.00899, -0.000835, 0.0142, 0.0512, 0.0266, -0.0555, 0.0, 0.0),
    8: (1.42, 0.0159, 0.124, -0.0915, 0.00291, -0.00396, 0.0058, 0.0178, -0.0299, 0.0185, -0.00571),
    9: (-8.07, -0.133, 0.0598, 0.079, -0.0971, 0.0374, -0.0123, 0.00549, 0.00413, -0.00227, -0.000554),
    10: (-4.21, -0.144, 0.0202, 0.0197, -0.0411, 0.024, 0.00394, -0.00574, 0.00106, 0.0, 0.0),
    11: (-4.82, -0.00553, -0.0835, 0.0374, -0.00201, -0.000423, -0.000793, -0.000185, 0.000159, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.442, 0.517, 1.535),  # 1
    (-7.985, 0.04, None),
    (0.0, 0.05, None),
    (36.736, 0.35, 1.535),
    (47.42, 0.04, None),  # 5
    (4.213, 0.3, 1.615),
    (2.003, 0.759, None),
    (-3.547, 0.696, 1.535),
    (-1.476, 0.111, None),
    (1.797, 0.55, 1.535),  # 10
    (0.976, 0.738, None),
    (0.0, 0.15, 1.518),
    (0.0, 0.7, None),  # 13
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
