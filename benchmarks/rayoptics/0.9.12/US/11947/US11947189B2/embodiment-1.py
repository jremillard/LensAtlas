"""Camera lens, 9 elements, 5.45 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.89492, -0.010336, 0.0067712, 0.0034489, -0.0019053, 0.00056056, -2.8576e-05, -1.4365e-06),
    2: (-7.7549, -0.031036, 0.013619, 0.0061523, -0.00037439, -0.0006014, -0.00010757, 0.00015472),
    3: (-3.009, -0.028042, 0.012215, -0.0020023, -0.00068632, 0.00010066, 0.00010064, -5.8587e-05),
    4: (-27.927, -0.033909, 0.039339, -0.033192, 0.010851, -0.0011012, 8.1669e-05, -6.9287e-05),
    5: (-93.154, -0.054817, 0.051855, -0.02991, 0.0086177, -0.0016744, 0.00065567, -0.00013037),
    6: (-27.408, 0.0065146, -0.012902, 0.024422, -0.016546, 0.0041107, 5.7544e-05, -0.00011067),
    7: (-78.483, -0.0084888, -0.0016516, 0.0080585, -0.0038907, -0.00016359, 0.00060788, -0.00011469),
    8: (939.43, -0.017501, 0.0046735, -0.0069947, 0.0015586, 0.00024621, -0.00016504, 2.1783e-05),
    9: (360.21, -0.0063675, -4.9996e-05, 0.00063284, -0.0017796, -3.1546e-05, 0.00017636, -3.6118e-05),
    10: (999.99, -0.038952, 0.0060055, -0.00071787, -0.00036441, -4.7899e-05, 2.2676e-05, 6.0257e-06),
    11: (-108.92, -0.0070833, -0.017614, 1.9972e-05, 0.00052914, 1.1565e-05, 3.3925e-05, -5.4554e-06),
    12: (-141.93, -0.04116, 0.015623, -0.0081902, -0.0031623, 0.0036437, -0.0010476, 0.00010336),
    13: (0.38785, -0.002528, 0.030351, -0.024777, 0.010352, -0.0019966, 0.00013206, 2.013e-06),
    14: (-15.779, -0.033054, 0.031539, -0.017682, 0.0057727, -0.00091728, 5.9724e-05, -7.2411e-07),
    15: (-10.649, -0.024995, 0.0081905, -0.0055249, 0.0013283, -0.00020052, 1.5779e-05, 1.9718e-07),
    16: (-11.43, -0.011262, 0.0031582, -0.0014953, 0.00028058, -2.1129e-05, 3.9805e-07, 1.2167e-08),
    17: (2.3294, -0.097875, 0.02454, -0.003465, 0.00035165, -2.6144e-05, 1.2117e-06, -2.482e-08),
    18: (-3.5627, -0.071352, 0.020952, -0.0043785, 0.00059338, -4.8332e-05, 2.1255e-06, -3.8505e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.988, 0.32, 1.5444),  # 1
    (2.218, 0.1, None),
    (1.755, 0.559, 1.5444),
    (6.431, 0.139, None),
    (5.144, 0.462, 1.64),  # 5
    (2.785, 0.18, None),
    (5.688, 0.608, 1.5444),
    (-52.817, 0.313, None),
    (32.614, 0.376, 1.5444),
    (-239.598, 0.125, None),  # 10
    (4.347, 0.316, 1.5444),
    (4.527, 0.292, None),
    (-3.311, 0.22, 1.64),
    (-3.907, 0.043, None),
    (2.725, 0.935, 1.5444),  # 15
    (5.396, 0.769, None),
    (9.992, 0.533, 1.5346),
    (2.413, 0.602, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.215, None),  # 20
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
