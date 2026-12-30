"""Miniature camera lens, 6 elements, 6 mm, f/1.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    2: (-0.1252, 0.002294, -0.0072186, 0.02615, -0.055658, 0.073568, -0.064675, 0.039341, -0.016922, 0.0051865, -0.0011256, 0.00016901, -1.6698e-05, 9.7643e-07, -2.5601e-08),
    3: (-0.4162, -0.13415, 0.29153, -0.56773, 0.79773, -0.8023, 0.58406, -0.31097, 0.12171, -0.034932, 0.0072571, -0.0010614, 0.00010359, -6.0546e-06, 1.6023e-07),
    4: (-0.9967, -0.12274, 0.30482, -0.62428, 0.92401, -0.98425, 0.76362, -0.43682, 0.18567, -0.058639, 0.013615, -0.0022643, 0.00025599, -1.7661e-05, 5.6201e-07),
    5: (-74.2506, 0.018852, 0.066147, -0.32057, 0.97434, -2.0695, 2.8907, -2.6968, 1.7291, -0.77528, 0.24341, -0.05255, 0.0074428, -0.00062336, 2.3417e-05),
    6: (-5.0349, 0.016507, 0.30724, -1.0284, 2.3846, -4.1046, 5.0782, -4.4669, 2.8022, -1.256, 0.39915, -0.08781, 0.012711, -0.0010883, 4.1706e-05),
    7: (0.6089, -0.097501, 0.33225, -0.098449, -2.7607, 12.329, -30.255, 49.262, -56.128, 45.504, -26.175, 10.453, -2.7591, 0.43336, -0.030711),
    8: (-0.0338, -0.17702, 0.014502, 0.8979, -5.3301, 18.475, -43.458, 72.36, -86.65, 74.799, -46.085, 19.75, -5.5896, 0.93864, -0.070794),
    9: (0.7299, -0.059796, -0.20759, 1.7526, -8.9994, 31.233, -76.051, 133.04, -169.15, 156.49, -104.22, 48.659, -15.108, 2.8004, -0.23437),
    10: (94.4995, -0.052774, 0.095478, -0.19416, 0.12081, 0.40627, -1.3248, 2.0117, -1.9256, 1.2469, -0.55524, 0.16781, -0.032903, 0.0037753, -0.00019232),
    11: (-99.0, -0.21257, 0.49145, -1.1728, 2.254, -3.3338, 3.7319, -3.1477, 1.9917, -0.93663, 0.32153, -0.078061, 0.012668, -0.0012305, 5.4008e-05),
    12: (-13.3042, -0.22728, 0.056575, 0.17048, -0.45423, 0.69463, -0.73778, 0.56088, -0.30773, 0.12173, -0.034334, 0.0067245, -0.00086815, 6.6374e-05, -2.2748e-06),
    13: (-1.0, -0.37179, 0.29665, -0.21002, 0.087283, 0.030028, -0.085576, 0.075104, -0.040292, 0.014624, -0.0036726, 0.0006307, -7.0838e-05, 4.6951e-06, -1.3938e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.1233, None),  # 1
    (2.7, 0.9218, 1.55),
    (2.7652, 0.0269, None),
    (1.7805, 1.1987, 1.55),
    (13.0169, 0.0781, None),  # 5
    (-9.0955, 0.24, 1.67),
    (3.2049, 0.2296, None),
    (1.8386, 0.267, 1.67),
    (2.3778, 1.1576, None),
    (-126.314, 0.5493, 1.67),  # 10
    (-103.1972, 0.3063, None),
    (1.7899, 0.3101, 1.55),
    (1.5714, 0.2784, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.7249, None),  # 15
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
