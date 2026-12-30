"""Miniature camera lens, 8 elements, 7.02 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.4137, 0.009007, -0.009865, 0.0193, -0.0206, 0.01375, -0.005713, 0.001428, -0.0001946, 1.083e-05),
    3: (0.0, 0.03436, -0.07935, 0.1478, -0.1715, 0.1285, -0.06216, 0.01873, -0.00319, 0.000234),
    4: (-0.00793, 0.0107, -0.07766, 0.1543, -0.1862, 0.1448, -0.07268, 0.02273, -0.004021, 0.0003065),
    5: (-1.969, -0.007693, 0.01518, -0.04237, 0.08386, -0.09409, 0.06348, -0.02564, 0.005753, -0.0005493),
    6: (0.0, 0.01096, -0.02269, 0.06627, -0.09977, 0.09621, -0.05935, 0.02227, -0.004577, 0.00039),
    7: (0.0, -0.006892, 0.008386, -0.01945, 0.03244, -0.03175, 0.01771, -0.005748, 0.0009787, -6.521e-05),
    8: (0.0, -0.03956, 0.04339, -0.1102, 0.1559, -0.1359, 0.07204, -0.02249, 0.003733, -0.0002395),
    9: (0.0, -0.05754, 0.01932, 0.03706, -0.09616, 0.1027, -0.06245, 0.02237, -0.004375, 0.0003594),
    10: (0.0, -0.1127, 0.1369, -0.168, 0.1493, -0.09182, 0.03805, -0.01016, 0.001594, -0.0001154),
    11: (0.0, -0.08461, 0.08953, -0.08554, 0.04982, -0.01748, 0.003197, -4.324e-05, -8.775e-05, 1.048e-05),
    12: (0.0, -0.004333, 0.03406, -0.03575, 0.01764, -0.005788, 0.001314, -0.0001847, 1.196e-05, -1.492e-07),
    13: (0.0, -0.01832, 0.02024, -0.006689, 0.0002768, 0.0003785, -0.0001108, 1.429e-05, -9.111e-07, 2.296e-08),
    14: (-1.543, -0.03453, 0.008851, -0.005532, 0.001998, -0.0004169, 5.017e-05, -3.255e-06, 9.661e-08, -9.531e-10),
    15: (0.0, -0.003873, -0.007948, 0.000957, 0.0001862, -8.272e-05, 1.262e-05, -1.004e-06, 4.229e-08, -7.371e-10),
    16: (0.0, -0.08163, 0.02952, -0.007231, 0.001056, -9.073e-05, 4.797e-06, -1.645e-07, 3.452e-09, -2.544e-11),
    17: (-11.03, -0.03989, 0.01167, -0.002669, 0.0004015, -4.127e-05, 2.833e-06, -1.153e-07, 2.011e-09, 2.787e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.645, None),  # 1
    (2.693, 0.857, 1.5445),
    (11.3, 0.028, None),
    (4.289, 0.543, 1.6707),
    (2.506, 0.232, None),  # 5
    (5.245, 0.574, 1.5445),
    (216.791, 0.382, None),
    (-7.857, 0.61, 1.5445),
    (-15.978, 0.123, None),
    (0.0, 0.408, 1.6707),  # 10
    (0.0, 0.27, None),
    (-8.394, 0.811, 1.6142),
    (-10.588, 0.03, None),
    (2.686, 0.392, 1.5348),
    (3.62, 0.817, None),  # 15
    (10.98, 0.764, 1.5348),
    (2.95, 0.285, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.8, None),  # 19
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
