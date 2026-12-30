"""Projection lens for a television tube, 78.18 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.877e-06, 4.169e-10, 4.372e-13, -2.819e-16, 9.486e-20, -1.511e-23),
    2: (0.0, -1.237e-06, 7.071e-10, -2.489e-15, 1.034e-16, -7.923e-20, 1.838e-23),
    5: (-1.0, 1.231e-06, 6.586e-10, 4.893e-13, 1.141e-17, -1.471e-19, 1.252e-22),
    6: (-1.0, 1.683e-06, 1.407e-09, -1.069e-14, 1.236e-16, 4.008e-20, 1.138e-22),
    7: (0.01, -7.644e-06, 1.287e-08, -1.152e-11, 6.381e-15, -2.734e-18, 7.962e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-315.328, 8.0, 1.492),  # 1
    (-169.809, 35.138, None),
    (70.326, 19.5, 1.527),
    (-270.522, 12.912, None),
    (236.802, 9.0, 1.492),  # 5
    (-232.758, 47.919, None),
    (-39.507, 3.5, 1.586),
    (-42.0, 7.0, 1.417),
    (0.0, 0.0, None),  # 9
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
