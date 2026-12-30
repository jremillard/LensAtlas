"""Miniature camera lens, 6 elements, 3.53 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.66918, 0.0017526, 0.022059, -0.061935, 0.083146, -0.047234, 0.0, 0.0),
    2: (-1.0, -0.080148, 0.30288, -0.50425, 0.41289, -0.15306, 0.0, 0.0),
    4: (-24.56, -0.03959, 0.093316, -0.088016, -0.048394, 0.038308, 0.0, 0.0),
    5: (-7.5025, 0.0047711, 0.019018, -0.0025408, -0.059012, 0.013804, 0.025331, 0.0),
    6: (-22.155, -0.067126, 0.016918, -0.019985, -0.070183, 0.062874, 0.0043731, 0.0),
    7: (-3.4383, -0.09778, -0.049969, 0.015671, 0.074047, -0.07163, 0.017105, 0.0),
    8: (-4.854, -0.10439, -0.23887, 0.75574, -0.65798, 0.2662, -0.045607, 0.0),
    9: (-0.57018, -0.053481, -0.021658, 0.26535, -0.22883, 0.08962, -0.013733, 0.0),
    10: (-8.1733, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (0.607, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-18.886, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-4.1239, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.323, 0.465, 1.544),  # 1
    (-23.866, 0.021, None),
    (0.0, 0.077, None),
    (2.222, 0.24, 1.64),
    (1.418, 0.339, None),  # 5
    (10.222, 0.654, 1.566),
    (-3.797, 0.205, None),
    (-0.996, 0.25, 1.64),
    (-1.584, 0.05, None),
    (1.341, 0.28, 1.535),  # 10
    (3.424, 0.7, None),
    (2.392, 0.37, 1.535),
    (1.27, 0.492, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.258, None),  # 15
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
