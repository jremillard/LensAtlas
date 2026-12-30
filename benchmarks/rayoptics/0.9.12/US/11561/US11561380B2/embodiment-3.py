"""Fisheye lens for a camera, 0.945 mm, f/2.04, 213 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.047  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0, 7.72251e-06, 0.0, 0.0, 0.0),
    4: (-1.50814, 0.0088401, 0.0400497, -0.0216892, -0.00536846, 0.00582333),
    5: (0.0, -0.0350614, 0.0156806, -0.0275038, 0.0145123, 0.000329581),
    6: (0.0, 0.0188613, 0.0176225, -0.0211391, -0.00226131, 0.0112143),
    10: (0.0, 0.0699611, -0.113182, 0.105786, -0.0636463, 0.0195813),
    11: (0.0732395, 0.6053, -0.802068, 0.506018, -0.154055, 0.0116737),
    12: (-1.2712, 0.033229, -0.0277814, 0.035079, -0.016737, 0.00388748),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.875, 1.743, 1.876),  # 1
    (2.752, 1.773, None),
    (-23.346, 0.6, 1.546),
    (1.542, 1.033, None),
    (-12.117, 1.412, 1.641),  # 5
    (-2.01, 0.248, None),
    (0.0, 0.129, None),
    (6.667, 1.24, 1.7),
    (-2.411, 0.104, None),
    (-4.19, 0.5, 1.641),  # 10
    (1.458, 1.912, 1.546),
    (-1.894, 0.05, None),
    (0.0, 0.88, None),
    (0.0, 0.7, 1.5168),
    (0.0, 0.07, None),  # 15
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
out["fL1"] = None  # this program cannot calculate it
out["fL12"] = None  # this program cannot calculate it
out["fL56"] = None  # this program cannot calculate it
out["fR"] = None  # this program cannot calculate it
print(json.dumps(out))
