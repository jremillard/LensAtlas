"""Camera lens, 6 elements, 5.55 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.0057683, -0.036755, 0.2136, -0.75613, 1.7743, -2.8487, 3.173, -2.4469, 1.2798),
    2: (0.0, -0.027663, 0.020779, -0.070017, 0.21817, -0.41664, 0.46512, -0.25122, -0.034188, 0.14517),
    3: (0.0, -0.044408, -0.026205, 0.38534, -1.5779, 4.1503, -7.3563, 8.9345, -7.4473, 4.1884),
    4: (0.0, -0.033917, 0.087111, -0.32831, 1.1062, -2.2786, 2.7384, 1.4673, -0.6392, 1.639),
    5: (0.0, -0.04234, -0.053996, 0.22875, -0.83317, 2.1236, -3.8546, 4.9461, -4.4362, 2.7152),
    6: (0.0, -0.03101, -0.051976, 0.11522, -0.20009, 0.20173, -0.039252, -0.18634, 0.27537, -0.19277),
    7: (0.0, 0.015746, -0.079373, 0.0079983, 0.4525, -1.2119, 1.7583, -1.6383, 1.019, -0.42133),
    8: (0.0, -0.011024, -0.13189, 0.26536, -0.30773, 0.25924, -0.16011, 0.071408, -0.022595, 0.0049338),
    9: (0.0, -0.0069883, -0.10888, 0.14524, -0.12404, 0.073948, -0.031171, 0.0092829, -0.0019366, 0.00027617),
    10: (0.0, 0.033717, -0.073109, 0.056026, -0.029014, 0.010147, -0.0021845, 0.00021581, 1.4887e-05, -7.2165e-06),
    11: (0.0, -0.13521, -0.0024065, 0.025997, -0.013223, 0.0038425, -0.00073819, 9.74e-05, -8.8876e-06, 5.5224e-07),
    12: (-0.9704, -0.1545, 0.047899, -0.011729, 0.0023092, -0.00034491, 3.5095e-05, -2.0268e-06, 1.8741e-08, 6.1275e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0834, 0.7857, 1.55),  # 1
    (6.9125, 0.1546, None),
    (16.0594, 0.32, 1.68),
    (6.0822, 0.3555, None),
    (-147.0474, 0.52, 1.57),  # 5
    (-6.0814, 0.4247, None),
    (-2.2964, 0.38, 1.67),
    (-4.0383, 0.3121, None),
    (3.4618, 0.6658, 1.55),
    (376.7872, 0.8777, None),  # 10
    (6.2525, 0.5478, 1.55),
    (1.8554, 0.6524, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.314, None),  # 14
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
