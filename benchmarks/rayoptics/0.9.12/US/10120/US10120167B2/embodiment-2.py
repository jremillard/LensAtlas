"""Miniature camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.68619, 0.031476, 0.019168, 0.019784, -0.04612, -0.0070219, 0.056606, -0.074717),
    2: (55.964, -0.16466, 0.21889, -0.17406, -0.044398, -0.027696, -0.030246, -0.066674),
    3: (383.44, -0.050211, 0.31963, -0.26894, 0.06063, 0.016498, -0.2871, 0.22443),
    4: (35.098, 0.064017, 0.23799, -0.24458, -0.019444, 0.22228, 0.53083, -0.71585),
    5: (394.53, -0.24774, -0.035853, 0.15938, -0.71811, 0.28371, 1.6788, -1.7587),
    6: (115.81, -0.19796, -0.018335, 0.028284, -0.080247, -0.042949, 0.33248, -0.20316),
    7: (2.1647, 0.0018586, -0.0077907, 0.027197, -0.045077, 0.026487, -0.0031169, -0.0010042),
    8: (-3.6274, -0.059052, 0.022093, 0.020914, -0.014486, 0.0023903, 0.00041949, -0.00013527),
    9: (-27.473, -0.11765, 0.048419, -0.008739, 0.00076083, -5.3525e-06, -3.9634e-06, 1.6838e-07),
    10: (-8.209, -0.072877, 0.026435, -0.0070053, 0.0009609, -2.9262e-05, -8.5791e-06, 7.8727e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.323, 0.593, 1.5441),  # 1
    (7.607, 0.043, None),
    (-20.523, 0.26, 1.651),
    (5.828, 0.331, None),
    (-34.179, 0.141, 1.651),  # 5
    (-142.003, 0.456, None),
    (-4.509, 0.792, 1.5441),
    (-1.084, 0.335, None),
    (-3.582, 0.437, 1.5441),
    (1.456, 0.369, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.481, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
