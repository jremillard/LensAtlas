"""Miniature camera lens, 4 elements, 5.8 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (3.4022, -0.0084994, -0.0017163, -0.00045142, 0.0, 0.0),
    3: (0.5181, 0.001325, -0.00064911, 0.0002457, 0.0, 0.0),
    4: (-0.45708, 0.032817, -0.0020504, 0.0013072, 0.0, 0.0),
    6: (-2.9517, -0.01682, 0.004482, -0.00057865, 4.955e-05, -1.8579e-06),
    7: (-1.52469, -0.020378, 0.0012498, -6.0592e-05, 5.8964e-06, -7.7882e-07),
    8: (-2.0, -0.020906, 0.0017224, -8.2559e-05, -8.0884e-07, 8.186e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (8.763, 2.275, 1.58913),
    (-2.86, 0.841, None),
    (-1.618, 0.707, 1.5834),
    (-25.487, 1.804, 1.53048),  # 5
    (-2.436, 0.255, None),
    (2.357, 1.045, 1.53048),
    (1.842, 1.0, None),
    (0.0, 0.5, 1.5168),
    (0.0, 1.210179, None),  # 10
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
