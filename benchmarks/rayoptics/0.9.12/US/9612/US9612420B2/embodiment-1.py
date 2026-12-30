"""Miniature camera lens, 6 elements, 4.202 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.00045634, 0.0067167, 0.018538, -0.039176, -0.010811, 0.095404, -0.074078, 0.0),
    3: (0.0, -0.03262, 0.14642, -0.163, 0.020028, 0.052441, -0.040075, 0.0),
    4: (-52.632, -0.074191, 0.081761, 0.049488, -0.16519, 0.058298, 0.021197, 0.0),
    5: (-6.1164, -0.011837, 0.0047243, 0.1672, -0.26924, 0.17021, -0.019152, 0.0),
    6: (0.0, -0.0098055, -0.054116, -0.0064053, 0.057636, -0.0059983, -0.0085519, 0.0),
    7: (-15.837, -0.048321, -0.064782, 0.020745, -0.002088, 0.018645, 0.00020068, 0.0),
    8: (0.0, -0.10989, -0.10395, 0.060374, -0.049845, 0.030895, 0.069315, -0.04132),
    9: (2.1865, -0.10633, -0.028371, 0.027606, 0.034445, -0.010053, 6.478e-05, 0.00091006),
    10: (-4.3343, -0.052276, -0.0023355, 0.10021, -0.051263, -0.0018825, 0.0049852, -0.0014282),
    11: (-0.78791, 0.13142, -0.041943, 0.029576, 0.0096793, -0.0046123, -0.0037577, 0.0012398),
    12: (-27.202, -0.15524, 0.093582, -0.065798, 0.038498, -0.012233, 0.0019047, -0.00011566),
    13: (-9.7729, -0.066804, 0.029213, -0.013656, 0.0044551, -0.00090849, 0.00010171, -4.6969e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.307, None),  # 1
    (1.625, 0.58, 1.535),
    (-14.725, 0.03, None),
    (3.523, 0.25, 1.636),
    (1.561, 0.352, None),  # 5
    (-14.348, 0.379, 1.535),
    (-2.934, 0.152, None),
    (-3.547, 0.264, 1.535),
    (-4.07, 0.254, None),
    (-0.873, 0.339, 1.636),  # 10
    (-1.148, 0.03, None),
    (2.377, 1.114, 1.535),
    (2.041, 0.613, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.556, None),  # 15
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
