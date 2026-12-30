"""Miniature camera lens, 7 elements, 9.03 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.44  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-4.6712, 0.020445, -0.0027991, 0.00078046, -0.0001787, 2.2991e-05, 3.0187e-06, -1.9911e-06, 3.4221e-07, -2.2723e-08),
    3: (14.6944, -0.0024528, 0.0013154, -0.0014571, 0.0011729, -0.00060681, 0.00019447, -3.7494e-05, 3.9805e-06, -1.8011e-07),
    4: (52.6837, -0.0014922, 0.0016743, -0.00053352, 0.00035773, -0.00020569, 8.0921e-05, -1.864e-05, 2.3145e-06, -1.1978e-07),
    5: (4.5428, 0.00014728, 0.0027439, -0.0017494, 0.0015709, -0.00086881, 0.00030107, -5.7943e-05, 5.3342e-06, -1.121e-07),
    6: (54.6633, -0.0079509, 0.0012422, -0.0023718, 0.0025091, -0.001737, 0.00076294, -0.00020676, 3.1775e-05, -2.1418e-06),
    7: (99.0, -0.0076853, 0.00041802, 0.00024856, -0.00093698, 0.00078995, -0.000347, 8.2256e-05, -9.694e-06, 3.9501e-07),
    8: (-99.0, -0.019923, 0.003432, -0.0052139, 0.0047863, -0.0030295, 0.0012379, -0.00031296, 4.4357e-05, -2.6868e-06),
    9: (95.319, -0.02071, 0.0055262, -0.0048233, 0.0029196, -0.0012406, 0.00035227, -6.2947e-05, 6.4022e-06, -2.7838e-07),
    10: (44.8065, -0.018236, 0.0051634, -0.0014809, 0.00026597, -3.6778e-05, 4.4147e-06, -4.719e-07, 3.7399e-08, -1.3843e-09),
    11: (-99.0, -0.020661, 0.0052106, -0.0010365, 0.00014379, -1.4081e-05, 9.8566e-07, -4.9622e-08, 1.8284e-09, -3.9572e-11),
    12: (-3.5621, -0.011112, 0.00040636, -3.7982e-05, 1.9256e-05, -5.9044e-06, 7.8618e-07, -5.49e-08, 2.0704e-09, -3.3732e-11),
    13: (33.8538, -0.0002441, -0.0012428, 0.00018995, -2.4769e-06, -3.043e-06, 4.1541e-07, -2.4588e-08, 7.0386e-10, -7.9547e-12),
    14: (-3.4244, -0.019194, 0.0030113, -0.00022928, 1.0973e-05, -3.4911e-07, 7.3559e-09, -9.791e-11, 7.3605e-13, -2.3362e-15),
    15: (-99.0, -0.011884, 0.0015255, -0.00011522, 5.2411e-06, -1.4029e-07, 1.7532e-09, 5.5105e-12, -3.9265e-13, 2.9892e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.9644, None),  # 1
    (3.0826, 1.1194, 1.55),
    (12.6565, 0.207, None),
    (18.7427, 0.4611, 1.67),
    (7.3519, 0.391, None),  # 5
    (14.8319, 0.4076, 1.55),
    (21.2958, 0.4522, None),
    (-173.521, 0.4603, 1.67),
    (36.5598, 0.5638, None),
    (21.3066, 0.7222, 1.65),  # 10
    (17.1068, 0.7746, None),
    (6.1436, 0.9426, 1.55),
    (-42.8565, 1.7173, None),
    (-4.3136, 0.6821, 1.54),
    (11.6051, 0.5469, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.3344, None),  # 17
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
