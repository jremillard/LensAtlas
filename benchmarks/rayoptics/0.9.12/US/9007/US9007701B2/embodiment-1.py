"""Miniature camera lens, 3 elements, 1.66 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.083  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.285089, 0.809493, -6.55865, 24.6357, -32.3734, 3.3875e-05, 0.0),
    2: (0.0, 1.20102, 7.77921, -63.5544, 502.402, 3.37193e-05, 0.0, 0.0),
    4: (-1.0, 0.0578415, 0.776011, -13.6539, 38.5854, 3.37163e-05, 0.0, 0.0),
    5: (-1.0, -0.188878, 1.11509, -10.8805, 24.7055, -24.6511, 3.35488e-05, 0.0),
    7: (-9.55189, -0.273318, 0.322964, -4.00107, 17.8682, -49.7574, -10.3708, 163.915),
    8: (-1.0, -2.44182, 8.21349, -21.2531, 27.7632, -14.3663, 5.50714, 3.40698e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.024749, 0.26, 1.64),  # 1
    (0.627784, 0.244, None),
    (0.0, 0.037, None),
    (5.388287, 0.763, 1.544),
    (-0.534619, -0.12, None),  # 5
    (0.0, 0.15, None),
    (0.917181, 0.23, 1.64),
    (0.508399, 0.6, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.59, None),  # 10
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
