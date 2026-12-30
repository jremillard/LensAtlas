"""Miniature camera lens, 6 elements, 3.95 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.76733, 0.225349, -0.21347, 0.183909, -0.14702, 0.0293978, -0.0207518),
    2: (25.0516, -0.0216164, 0.0197099, -0.141822, 0.380872, -0.565306, 0.320589),
    4: (47.9246, 0.0116518, 0.00870036, 0.323981, -0.995299, 1.42245, -0.699006),
    5: (-100.0, -0.00484819, -0.035783, 0.183209, -0.53942, 0.458355, -0.114126),
    6: (-1.0, -0.318795, -0.206893, 0.363879, -0.625335, 0.349471, 0.0),
    7: (-11.0335, -0.174282, -0.0425481, 0.11836, -0.0696751, 0.0546121, 0.0),
    8: (4.58466, 0.0549511, 0.0645882, -0.211647, 0.293254, -0.178246, 0.0417346),
    9: (-0.00218333, -0.0195873, 0.0151708, 0.00395151, 0.00237644, 0.0, 0.0),
    10: (0.2371, 0.0242258, 0.0019435, 0.00499062, 0.00442265, 0.0, 0.0),
    11: (-3.91262, -0.131643, 0.157331, -0.138987, 0.0688661, -0.0145365, 0.000838551),
    12: (-1.00001, -0.0404985, -0.026568, 0.0122995, -0.000984105, -0.00015606, 2.01264e-05),
    13: (-6.57332, -0.0630975, 0.0194809, -0.0071536, 0.00165201, -0.000220339, 1.27548e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5362, 0.515, 1.544),  # 1
    (-13.3629, -0.001, None),
    (0.0, 0.075, None),
    (-8.3893, 0.25, 1.633),
    (8.4403, 0.51, None),  # 5
    (-3.5248, 0.258, 1.634),
    (-7.1547, 0.132, None),
    (-3.0613, 0.494, 1.544),
    (-1.99768, 0.178, None),
    (-1.67785, 0.557, 1.544),  # 10
    (-0.75404, 0.05, None),
    (10.5263, 0.498, 1.535),
    (0.82209, 0.7, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.502, None),  # 15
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
