"""Miniature camera lens, 6 elements, 3.61 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-9.0793, -0.057045, -0.0020636, -0.051222, 0.033114, 0.029947, 0.0, 0.0),
    2: (-20.0, -0.29084, 0.71715, -1.3034, 1.3217, -0.49058, 0.0, 0.0),
    4: (-4.1759, -0.28735, 0.73227, -1.4795, 1.4482, -0.66599, 0.0, 0.0),
    5: (0.0, -0.21301, -0.057416, 0.013737, -0.24556, 0.44447, -0.24219, 0.0),
    6: (2.978, -0.16309, -0.12119, 0.017507, 0.28645, -0.242, 0.11166, 0.0),
    7: (-0.85821, -0.13767, -0.089367, 0.021547, 0.138, -0.18385, 0.11575, 0.0),
    8: (-3.3423, -0.33833, 0.055427, 0.56004, -0.6675, 0.446, -0.13678, 0.0),
    9: (2.5122, -0.31879, 0.30804, 0.013761, -0.089913, 0.091626, -0.030292, 0.0),
    10: (-8.7031, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (3.0, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-8.2524, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-2.9176, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.342, 0.324, 1.544),  # 1
    (-940.62, -0.019, None),
    (0.0, 0.059, None),
    (4.641, 0.384, 1.544),
    (-505.418, 0.252, None),  # 5
    (-11.967, 0.342, 1.535),
    (-4.139, 0.271, None),
    (-0.894, 0.283, 1.64),
    (-2.477, 0.03, None),
    (1.434, 0.35, 1.535),  # 10
    (3.847, 0.313, None),
    (1.687, 0.93, 1.535),
    (1.569, 0.492, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.583, None),  # 15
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
