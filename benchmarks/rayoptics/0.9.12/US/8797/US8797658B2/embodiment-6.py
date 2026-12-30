"""Miniature camera lens, 3 elements, 1.68 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.084  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.5208, 0.018473, 0.14489, -6.674, -59.077, 146.74, 0.0, 0.0),
    3: (-1.0, -0.839, -2.7848, 15.754, -259.28, 793.56, 0.0, 0.0),
    4: (-1.5466, -0.28422, -19.506, 244.88, -1435.1, 3182.8, 0.0, 0.0),
    5: (-0.38894, -1.7578, 10.236, -28.638, 81.284, -121.17, 83.2, 0.0),
    6: (-2.8171, -2.4503, 5.7758, -8.0951, 6.5404, -2.2106, 0.0, 0.0),
    7: (-2.4992, -1.5239, 2.9926, -3.6138, 1.8648, 0.47511, -1.0586, 0.37098),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.041, None),  # 1
    (0.856, 0.352, 1.566),
    (-8.753, 0.209, None),
    (-0.831, 0.415, 1.64),
    (-1.589, 0.176, None),  # 5
    (0.606, 0.325, 1.544),
    (0.561, 0.3, None),
    (0.0, 0.15, 1.517),
    (0.0, 0.223, None),  # 9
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
