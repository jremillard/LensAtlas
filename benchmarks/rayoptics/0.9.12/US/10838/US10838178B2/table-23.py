"""Miniature camera lens, 6 elements, 1.407 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.07  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0031346, -0.00015902, 1.2542e-06, 5.3177e-08, 0.0),
    4: (0.0, 0.0056022, -0.00015964, -1.434e-05, 3.9426e-05, -6.8962e-06),
    5: (0.0, -0.004505, 0.00038933, -0.00017346, 1.3536e-05, 0.0),
    6: (0.0, 0.00060523, 0.00014028, -1.799e-05, 2.4343e-06, 0.0),
    8: (0.0, 0.0027048, -0.00010313, 0.00017257, -1.3905e-05, 0.0),
    9: (0.0, 0.023799, -0.0062918, 0.0015517, -0.00014574, 0.0),
    10: (0.0, -0.0020156, -0.005922, 0.001344, -0.00013783, 0.0),
    11: (0.0, -0.021565, 0.00042991, 3.1232e-05, -2.0325e-05, 0.0),
    12: (0.0, -0.0098439, 6.6088e-05, 7.1416e-05, -6.8059e-06, 0.0),
    13: (0.0, 0.0054562, 0.00056331, -3.7914e-05, 1.3595e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.909, 1.5, 1.7725),  # 1
    (5.645, 2.612, None),
    (5000.0, 0.71, 1.544),
    (2.83, 2.878, None),
    (-5.137, 2.0, 1.64),  # 5
    (-3.603, 1.926, None),
    (0.0, 0.85, None),
    (4.604, 1.7, 1.544),
    (-2.975, 0.224, None),
    (-5.53, 0.64, 1.64),  # 10
    (2.752, 0.308, None),
    (3.339, 2.9, 1.59201),
    (-3.082, 0.16, None),
    (0.0, 0.7, 1.5168),
    (0.0, 1.898, None),  # 15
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
