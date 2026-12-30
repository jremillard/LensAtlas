"""Miniature camera lens, 6 elements, 5.01 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.022785, 0.003687, -0.0014207, 0.0027996, -0.00091188, -0.00010287, 0.00012364, 0.0),
    2: (-30.0, -0.031482, 0.046828, -0.034597, 0.012151, -0.00024616, -0.00058028, 0.0),
    4: (-1.5383, -0.10065, 0.061147, -0.016412, -0.017312, 0.020285, -0.0060231, 0.0),
    5: (-4.4543, -0.014482, -0.0010406, 0.021903, -0.021535, 0.0080771, 0.00090011, 0.0),
    6: (-30.0, -0.0063867, -0.038791, 0.046639, -0.053344, 0.02359, 0.0, 0.0),
    7: (3.0, -0.078856, 0.0064645, -0.0055884, 0.00052117, 0.0023063, 0.0, 0.0),
    8: (-0.60829, -0.068743, -0.010825, -0.0026535, -0.0016006, 0.0010115, 0.0017511, -0.00069981),
    9: (-1.0, 0.0076515, -0.025087, 0.0017813, 0.0019891, -0.00083235, 9.0906e-05, 0.0),
    10: (-7.6111, -0.041197, -0.0073067, 0.016033, -0.0045683, -0.00012575, 8.2435e-05, 8.433e-06),
    11: (-0.56575, 0.038342, -0.019952, 0.0061135, 0.0013683, -0.00020682, -0.00012981, 2.0785e-05),
    12: (-13.04, -0.07887, 0.027434, -0.011677, 0.0037974, -0.00069518, 6.6459e-05, -2.6706e-06),
    13: (-5.4087, -0.036041, 0.01029, -0.002738, 0.00047626, -5.1947e-05, 3.2537e-06, -8.8821e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.135, 0.867, 1.544),  # 1
    (28.413, 0.076, None),
    (0.0, -0.026, None),
    (4.107, 0.24, 1.64),
    (2.116, 0.412, None),  # 5
    (-27.946, 0.535, 1.544),
    (-25.333, 0.201, None),
    (3.599, 0.497, 1.544),
    (9.735, 0.765, None),
    (-1.224, 0.369, 1.544),  # 10
    (-1.597, 0.05, None),
    (1.794, 1.0, 1.535),
    (1.605, 0.6, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.505, None),  # 15
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
