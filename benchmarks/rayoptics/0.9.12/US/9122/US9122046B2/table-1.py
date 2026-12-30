"""Miniature camera lens, 5 elements, 3.828 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.8954916, 0.0242, 0.01422, -0.01076, -0.05565, 0.120613, -0.09932, 0.016345),
    2: (-231.1665, 0.060716, -0.12713, 0.026144, -0.00189, -0.03671, 0.061038, -0.03514),
    3: (-27.63517, 0.036591, -0.02609, -0.11023, 0.012853, 0.113169, -0.0493, -0.00525),
    4: (-7.79272, 0.12838, -0.02939, -0.02248, 0.009826, 0.009093, 0.056806, -0.0374),
    5: (5.8213, -0.12136, 0.091335, -0.06001, 0.056711, 0.019083, -0.03535, 0.011662),
    6: (-1.602019, 0.021713, -0.05982, 0.020687, 0.007709, 0.001604, -0.00153, -0.00031),
    7: (0.0, 0.021932, -0.00064, -0.00076, 0.0, 0.0, 0.0, 0.0),
    8: (-8.585397, -0.02242, 0.000298, 0.000621, 0.0, 0.0, 0.0, 0.0),
    9: (-4.783519, -0.05717, 0.002523, 0.000647, 0.0, 0.0, 0.0, 0.0),
    10: (-4.821969, -0.06418, 0.006998, -0.00069, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.602276, 0.72395, 1.5146),  # 1
    (-9.520312, 0.02, None),
    (3.413151, 0.2, 1.6332),
    (1.534034, 0.8288442, None),
    (-2.919626, 0.7927069, 1.5441),  # 5
    (-0.9711592, 0.02, None),
    (-13.95642, 0.3, 1.5146),
    (1.192398, 0.15, None),
    (0.8331096, 0.3631507, 1.5441),
    (0.8761158, 0.35, None),  # 10
    (0.0, 0.3, 1.5231),
    (0.0, 0.751086193, None),  # 12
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
