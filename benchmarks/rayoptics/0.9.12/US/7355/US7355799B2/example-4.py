"""Projection lens, 13 elements, focal length 1, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    1: (-148.9081, 0.00025756, 0.0076571, -0.0017172, -0.00021524, 0.00014632, -1.7353e-05, -1.5775e-06, 5.2827e-07, -3.5084e-08),
    2: (-1.2324, 0.00057968, 0.0069281, -0.0022845, 5.2799e-05, 4.3642e-05, -3.6897e-06, 8.9261e-07, -2.489e-07, 1.5527e-08),
    16: (0.0, 0.0, 0.013376, 0.0, -0.00018188, 0.0, 7.8196e-05, 0.0, 0.00019514, 0.0),
    17: (0.0, 0.0, 0.015008, 0.0, -0.00034795, 0.0, -1.8341e-05, 0.0, 0.00012016, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.8689, 1.491),  # 1
    (11.6976, 1.1922, None),
    (6.5386, 0.2998, 1.80517),
    (2.9741, 2.0399, None),
    (-58.2045, 0.2498, 1.7725),  # 5
    (2.6208, 1.5989, 1.62588),
    (-3.1504, 0.2498, 1.804),
    (9.0778, 6.9389, None),
    (0.0, 1.1867, None),
    (0.0, 1.0501, None),  # 10
    (3.3158, 0.4803, 1.84665),
    (21.3133, 0.9708, None),
    (-6.0931, 0.1624, 1.804),
    (2.3791, 1.1644, 1.497),
    (-2.8852, 0.025, None),  # 15
    (-4.5561, 0.3741, 1.491),
    (-12.165, 0.025, None),
    (8.1243, 1.0703, 1.497),
    (-1.9828, 0.1686, 1.834),
    (4.0303, 0.9981, 1.48749),  # 20
    (-4.5083, 0.0626, None),
    (10.0221, 1.2083, 1.497),
    (-3.2706, 3.2826, None),
    (0.0, 1.499, 1.835),
    (0.0, 3.5351, 1.5168),  # 25
    (0.0, 0.002882385, None),  # 26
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
