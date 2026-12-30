"""Miniature camera lens, 6 elements, 3.68 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.066551, -0.13004, 0.25655, -0.46812, 0.34374, -0.12206, 0.0, 0.0),
    2: (-6.5559, -0.12983, 0.87976, -1.8486, 1.7928, -0.71223, 0.0, 0.0),
    4: (-5.0994, -0.16839, 0.85828, -1.6121, 1.4785, -0.403, 0.0, 0.0),
    5: (-17.565, -0.11775, -0.020722, 0.10966, -0.082521, -0.13566, 0.47317, 0.0),
    6: (1.4593, -0.29291, -0.0062942, -0.037395, 0.17631, 0.19933, -0.24101, 0.0),
    7: (3.0, -0.34015, -0.025717, -0.0028111, 0.24774, -0.11011, -0.032864, 0.0),
    8: (-3.6708, -0.33483, 0.10301, 0.49124, -0.68986, 0.53815, -0.17648, 0.0),
    9: (-0.070259, -0.27649, 0.30532, 0.0043277, -0.11447, 0.055969, 0.0097684, 0.0),
    10: (-8.1393, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023767, 0.0),
    11: (3.0, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-19.725, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-2.996, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.993, 0.241, 1.64),  # 1
    (1.33, 0.184, None),
    (0.0, -0.139, None),
    (1.366, 0.453, 1.544),
    (-15.18, 0.427, None),  # 5
    (-5.603, 0.294, 1.544),
    (-6.912, 0.203, None),
    (-1.079, 0.25, 1.64),
    (-1.834, 0.039, None),
    (1.577, 0.33, 1.544),  # 10
    (4.294, 0.411, None),
    (2.705, 0.962, 1.535),
    (1.652, 0.45, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.495, None),  # 15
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
