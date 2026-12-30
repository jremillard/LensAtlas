"""Miniature camera lens, 8 elements, 5.95 mm, f/1.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-5.4144, 0.031539, -0.013276, 0.011583, -0.0070189, 0.0021032, 7.3105e-05, -0.00025216, 6.8599e-05, -6.1409e-06),
    3: (11.347, 0.0058744, -0.017286, 0.0084997, -0.0022091, 0.0024873, -0.0024747, 0.0011393, -0.00024835, 2.1056e-05),
    4: (41.565, 0.013102, -0.033441, 0.018816, -0.0011171, -0.0028513, 0.0010251, -1.8883e-05, -4.3062e-05, 5.3771e-06),
    5: (1.943, 0.016078, -0.030764, 0.025164, -0.012397, 0.0042421, -0.00095621, 3.9911e-05, 4.4879e-05, -7.8099e-06),
    6: (-39.387, 0.0067637, -0.026504, 0.014123, -0.006749, 0.0038431, -0.0019233, 0.00053945, -5.9856e-05, 7.422e-07),
    7: (17.047, 0.013493, -0.030329, 0.020879, -0.014288, 0.009437, -0.0043419, 0.0011885, -0.00016997, 9.7088e-06),
    8: (86.152, -0.004246, 0.012703, -0.03446, 0.034249, -0.020164, 0.007689, -0.0018612, 0.00025693, -1.5158e-05),
    9: (43.719, -0.00073446, -0.039692, 0.045891, -0.032627, 0.015461, -0.0049496, 0.0010295, -0.00012521, 6.6968e-06),
    10: (27.051, 0.02313, -0.049253, 0.034517, -0.0094288, -0.00072124, 0.0011855, -0.00032652, 4.034e-05, -1.9667e-06),
    11: (73.095, 0.03088, -0.042014, 0.021053, -0.004146, -0.00045341, 0.000395, -8.0544e-05, 7.3747e-06, -2.589e-07),
    12: (-7.7767, -0.022194, 0.027051, -0.02336, 0.010763, -0.0029707, 0.00048533, -4.5191e-05, 2.0945e-06, -2.99e-08),
    13: (-10.821, -0.067149, 0.05404, -0.030021, 0.010709, -0.0024775, 0.00036392, -3.2496e-05, 1.6066e-06, -3.38e-08),
    14: (-6.2684, -0.018319, 0.0013249, -0.00062703, 0.00028694, -6.6995e-05, 8.9952e-06, -8.332e-07, 5.26e-08, -1.5e-09),
    15: (-4518.3, 0.031548, -0.021166, 0.007294, -0.0015404, 0.00020769, -1.8187e-05, 1.0062e-06, -3.2e-08, 4e-10),
    16: (0.5125, -0.03703, 0.0051616, 0.00041627, -0.00021318, 2.9227e-05, -2.0793e-06, 8.2e-08, -1.7e-09, 0.0),
    17: (-13.917, -0.021771, 0.00373, -0.00026282, -2.5931e-05, 7.323e-06, -7.216e-07, 3.78e-08, -1e-09, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.615, None),  # 1
    (2.888, 0.866, 1.545),
    (10.691, 0.093, None),
    (12.438, 0.295, 1.671),
    (7.381, 0.372, None),  # 5
    (16.126, 0.347, 1.671),
    (11.864, 0.164, None),
    (19.537, 0.785, 1.545),
    (-15.748, 0.091, None),
    (-12.129, 0.399, 1.643),  # 10
    (-21.132, 0.287, None),
    (5.077, 0.417, 1.588),
    (2.929, 0.26, None),
    (2.605, 0.736, 1.545),
    (-89.204, 1.044, None),  # 15
    (-8.231, 0.556, 1.545),
    (3.743, 0.351, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.461, None),  # 19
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
