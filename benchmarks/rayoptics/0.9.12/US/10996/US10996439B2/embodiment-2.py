"""Wide-angle lens, 5 elements, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-8.2837, 0.013444, -0.0021683, 0.00026176, -2.0196e-05, 9.4504e-07, -2.4285e-08, 2.6692e-10),
    2: (-14.5563, 0.014391, -0.0031393, 0.00057988, -7.1213e-05, 5.2216e-06, -2.0165e-07, 3.1301e-09),
    3: (1.2441, 0.033415, -0.068953, 0.052354, -0.023181, 0.0059166, -0.00081041, 4.575e-05),
    4: (0.0156, -0.14153, 0.24727, -0.46011, 0.61033, -0.49301, 0.21376, -0.037935),
    5: (3.9689, -0.001157, -0.0057705, 0.0033514, -0.0015279, 0.0004023, -4.4255e-05, 3.2768e-07),
    6: (3.9839, -0.042088, 0.014316, -0.0065834, 0.0018045, -0.00026685, 7.5067e-06, 1.7583e-06),
    7: (-6.1902, -0.015253, 0.011563, -0.0056169, 0.0016007, -0.00025882, 2.1654e-05, -7.246e-07),
    8: (0.8792, -0.040492, 0.023683, -0.0083671, 0.0019269, -0.00025104, 1.5829e-05, -3.4332e-07),
    9: (-0.8903, -0.076142, 0.01551, -0.010099, 0.0043318, -0.00090325, 9.2739e-05, -3.8153e-06),
    10: (-1.9598, 0.0083394, -0.031734, 0.015169, -0.0041147, 0.00066814, -5.8466e-05, 2.0611e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.3373, 1.021, 1.53),  # 1
    (-2.0289, 0.1104, None),
    (3.4698, 0.6458, 1.62),
    (1.3824, 1.343, None),
    (11.9613, 1.2676, 1.53),  # 5
    (-4.6623, 0.1583, None),
    (3.3498, 1.4003, 1.53),
    (-6.3859, 0.5733, None),
    (1.8592, 1.0404, 1.53),
    (1.8534, 0.9387, None),  # 10
    (0.0, 0.21, 1.51),
    (0.0, 0.1103, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
