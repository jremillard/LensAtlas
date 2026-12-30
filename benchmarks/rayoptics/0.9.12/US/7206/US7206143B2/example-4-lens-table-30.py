"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.7442, -0.017837, -0.0056534, -0.0002954, 0.0),
    4: (0.0, 0.0074894, 0.029077, -0.016418, 0.0),
    6: (-572.4727, 0.025527, -0.0084825, 0.0013034, 0.0),
    7: (-1.8546, -0.0027323, 0.0024305, -0.00030941, 0.0),
    8: (-3.5723, -0.0067489, -0.0020623, 0.00061861, -3.8329e-05),
    9: (-2.5764, -0.012584, 0.000463, 7.13e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.8944, 0.7253, 1.52542),  # 1
    (-4.0192, 0.05, None),
    (0.0, 0.15, None),
    (98.0982, 0.6, 1.58423),
    (2.6299, 0.7592, None),  # 5
    (-10.9088, 1.033, 1.52542),
    (-3.0597, 0.2, None),
    (1.7442, 0.9, 1.52542),
    (1.4835, 1.5, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.2, None),  # 11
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
