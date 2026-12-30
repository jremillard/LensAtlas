"""Camera lens, 5 elements, 16.049 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.8  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.1723, -0.0016573, -2.3491e-05, 5.3021e-07, -4.3832e-09, 6.3671e-11),
    2: (-0.1911, -0.0030158, -3.4045e-05, 1.3726e-06, -1.7734e-08, -3.5995e-10),
    4: (-42.3238, 0.0039503, -0.00037269, 2.3639e-05, -8.1263e-07, 1.1885e-08),
    5: (0.5336, 0.00042256, -1.262e-06, 1.1565e-06, -7.0687e-08, 2.2078e-09),
    9: (13.2218, -0.00046476, -1.4235e-05, 3.6188e-06, -5.1263e-07, 2.7988e-08),
    10: (2.6343, -0.00036322, -5.485e-06, 6.0978e-07, -4.0848e-08, 1.4371e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.0152, 2.0876, 1.63),  # 1
    (5.2402, 2.966, None),
    (0.0, 0.4097, None),
    (10.0321, 3.4883, 1.6),
    (-12.8979, 0.1, None),  # 5
    (8.4685, 2.9937, 1.61),
    (-36.4575, 2.6974, 1.88),
    (5.5332, 2.4196, None),
    (-15.2924, 3.2239, 1.7),
    (-9.6869, 1.0, None),  # 10
    (0.0, 0.55, 1.52),
    (0.0, 2.3764, None),
    (0.0, 0.5, 1.52),
    (0.0, 0.125, None),  # 14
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
