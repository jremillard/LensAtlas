"""Miniature camera lens, 7 elements, 6.826 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 6.599e-05, 0.0024823, -0.0039367, 0.0044393, -0.0031783, 0.0014355, -0.00039387, 5.9667e-05, -3.8186e-06),
    2: (0.0, 0.002459, -0.0078167, 0.018427, -0.02321, 0.017354, -0.0079749, 0.0022117, -0.00033908, 2.2022e-05),
    3: (0.0, 0.0088981, -0.0058969, 0.020114, -0.03076, 0.026749, -0.013967, 0.0043518, -0.00074463, 5.3711e-05),
    4: (0.0, 0.012363, 0.003978, 0.0037016, -0.014547, 0.019928, -0.014174, 0.0056811, -0.0012032, 0.00010478),
    5: (0.0, -0.018442, 0.0048147, -0.014126, 0.021495, -0.018953, 0.010301, -0.0033909, 0.00063685, -5.3171e-05),
    6: (0.0, -0.020658, 0.0067006, -0.015256, 0.017893, -0.012589, 0.0056323, -0.0015776, 0.00026727, -2.137e-05),
    7: (0.0, -0.012383, -0.0014026, -0.0036404, 0.0042326, -0.0037801, 0.00226, -0.00084371, 0.00017721, -1.5384e-05),
    8: (0.0, -0.01446, -0.00045483, -0.00038804, -0.00031666, 0.00014553, 4.1269e-06, -1.7615e-05, 4.5697e-06, -3.7951e-07),
    9: (0.0, -0.047461, 0.025599, -0.011604, 0.0033781, -0.00066821, 8.6779e-05, -7.139e-06, 3.1459e-07, -3.4e-09),
    10: (0.0, -0.081306, 0.034604, -0.011865, 0.0027575, -0.0004193, 4.0675e-05, -2.4054e-06, 7.8142e-08, -1.0506e-09),
    11: (-0.73433, -0.027797, -0.00012483, 0.0014986, -0.00080887, 0.00019505, -2.3813e-05, 1.4611e-06, -3.7821e-08, 1.4893e-10),
    12: (0.0, 0.015454, -0.011223, 0.0032543, -0.0007656, 0.00012743, -1.3256e-05, 8.0587e-07, -2.6001e-08, 3.4152e-10),
    13: (0.0, -0.051183, 0.0077242, -0.00071641, 9.3919e-05, -1.1687e-05, 8.902e-07, -3.8552e-08, 8.8632e-10, -8.4454e-12),
    14: (-0.30619, -0.05087, 0.010055, -0.0018975, 0.00027516, -2.6923e-05, 1.676e-06, -6.3334e-08, 1.3215e-09, -1.1669e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.532, 0.974, 1.545),  # 1
    (11.843, 0.061, None),
    (9.952, 0.24, 1.67),
    (4.479, 0.544, None),
    (11.239, 0.304, 1.67),  # 5
    (10.676, 0.314, None),
    (-246.68, 0.67, 1.545),
    (-13.166, 0.696, None),
    (6.601, 0.429, 1.5661),
    (3.919, 0.326, None),  # 10
    (3.175, 0.652, 1.545),
    (12.287, 1.049, None),
    (-15.991, 0.554, 1.5346),
    (4.046, 0.305, None),
    (0.0, 0.21, 1.5163),  # 15
    (0.0, 0.571, None),  # 16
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
