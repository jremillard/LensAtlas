"""Dot projector lens, 3 lenses, 3.38 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.5285, 0.17403, 0.08547, -0.37411, 1.2943, -2.004, 1.2411, -0.25877),
    2: (1.6762, 0.51397, 2.0099, -13.364, 372.3, -3813.0, 21958.0, -52625.0),
    3: (3.4122, 0.3078, 1.3245, 4.4444, -7.0268, 45.587, -213.99, 279.58),
    4: (0.3234, 0.64853, 0.070267, 3.3372, -11.37, 46.156, -100.47, 86.258),
    5: (1.3166, 0.5808, -0.27377, 2.558, -8.4375, 26.202, -48.557, 38.617),
    6: (-2.1044, -0.22184, 0.01086, 0.052973, -0.40158, 0.8017, -0.83079, 0.26656),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.0619, 0.9658, 1.79),  # 1
    (0.8063, 0.5334, None),
    (-1.4219, 0.6143, 1.53),
    (-0.9146, 0.0779, None),
    (-1.1873, 0.7586, 1.53),  # 5
    (-1.0189, 0.05, None),
    (0.0, 500.0, None),  # 7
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
