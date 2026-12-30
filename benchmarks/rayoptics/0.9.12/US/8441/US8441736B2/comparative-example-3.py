"""Projection lens, 5 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (0.0, -0.12692, -0.037693, -0.93956, 2.0555, -0.05806, -3.4249, 3.566, -1.2554, 0.031053, 0.018421, 0.0093036, 0.0042929),
    2: (-1.0, -0.13408, -0.085769, 0.011393, -0.60226, 2.0039, 1.8231, -7.6313, 5.3009, -0.32188, -0.19071, -0.10047, -0.049146),
    10: (0.0, 0.0, -0.0544, -0.034578, 0.069349, -0.03612, -0.038393, 0.0011149, 0.017011, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 0.043135, 0.055315, -0.10194, 0.0097777, 0.038552, 0.0034088, -0.012395, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.753, 0.15, 1.491),  # 1
    (0.659, 1.7, None),
    (0.0, 0.9, None),
    (1.539, 0.35, 1.6069),
    (-9.65, 1.09, None),  # 5
    (-0.938, 0.06, 1.8467),
    (4.004, 0.0, None),
    (4.13, 0.47, 1.713),
    (-1.141, 0.01, None),
    (1.425, 0.48, 1.491),  # 10
    (-3.991, 0.46, None),
    (0.0, 1.54, 1.5163),
    (0.0, -0.003939306, None),  # 13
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
