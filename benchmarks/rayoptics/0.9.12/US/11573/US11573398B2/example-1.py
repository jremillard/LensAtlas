"""Miniature camera lens, 6 elements, 5.53 mm, f/1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.003, 0.0015326, -0.0085588, 0.032566, -0.064599, 0.07574, -0.053991, 0.022849, -0.0052708, 0.00050345),
    3: (-99.0, -0.025363, 0.012089, 0.066068, -0.1751, 0.22724, -0.17642, 0.081824, -0.020882, 0.0022553),
    4: (60.8177, -0.072632, 0.088957, -0.056239, 0.037385, -0.049016, 0.055429, -0.036044, 0.012293, -0.001711),
    5: (2.7436, -0.03237, 0.025938, 0.22243, -0.89022, 1.9293, -2.5512, 2.0249, -0.88251, 0.16252),
    6: (82.3359, -0.060923, -0.028781, 0.26919, -1.0164, 2.125, -2.6991, 2.0581, -0.86827, 0.15603),
    7: (98.0, -0.081241, 0.042987, -0.058281, 0.036326, 0.0067611, -0.04318, 0.04308, -0.01989, 0.0036763),
    8: (-74.8105, -0.12332, 0.082945, -0.10545, 0.11285, -0.092535, 0.053844, -0.020116, 0.004217, -0.0003757),
    9: (0.0, -0.11913, 0.077983, -0.083687, 0.076652, -0.050416, 0.022826, -0.0065447, 0.0010549, -7.2602e-05),
    10: (-73.9863, -0.053717, -0.00058393, 0.0090888, -0.014563, 0.010089, -0.0038505, 0.00084586, -9.8107e-05, 4.575e-06),
    11: (-0.7945, 0.0067889, -0.014698, 0.01621, -0.011033, 0.0045705, -0.0010882, 0.00014634, -1.0377e-05, 3.0213e-07),
    12: (-3.0434, -0.043221, 0.020084, -0.0055993, 0.0015342, -0.00031706, 4.1358e-05, -3.2061e-06, 1.3565e-07, -2.4226e-09),
    13: (59.0515, 0.011088, -0.011226, 0.004586, -0.0012415, 0.00021662, -2.4089e-05, 1.6381e-06, -6.1426e-08, 9.642e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6269, None),  # 1
    (1.9379, 0.9177, 1.55),
    (8.924, 0.1064, None),
    (11.1287, 0.3, 1.67),
    (4.1871, 0.37, None),  # 5
    (32.6072, 0.4056, 1.55),
    (-3404.8439, 0.3199, None),
    (45.8271, 0.37, 1.67),
    (28.0669, 0.5173, None),
    (16.3231, 0.7882, 1.55),  # 10
    (-2.2357, 0.5037, None),
    (-1.3682, 0.4995, 1.54),
    (-32.056, 0.6206, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2862, None),  # 15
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
