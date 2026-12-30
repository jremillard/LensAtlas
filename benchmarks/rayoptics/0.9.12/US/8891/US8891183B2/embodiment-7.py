"""Miniature camera lens, 6 elements, 3.62 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.7367, -0.058877, -0.015218, -0.11046, 0.071568, -0.0052634, 0.0, 0.0),
    2: (-20.0, -0.42876, 0.80126, -1.3444, 1.3712, -0.61886, 0.0, 0.0),
    4: (-9.1905, -0.40791, 0.76732, -1.1857, 1.1483, -0.65028, 0.0, 0.0),
    5: (-11.423, -0.25103, -0.071893, 0.093354, -0.33776, 0.38789, -0.15975, 0.0),
    6: (-16.42, -0.17332, -0.20599, -0.060796, 0.32643, -0.25277, 0.21556, 0.0),
    7: (-15.689, -0.099585, -0.2179, 0.084959, 0.13792, -0.19628, 0.16262, 0.0),
    8: (-3.4212, -0.39556, 0.062201, 0.5284, -0.61962, 0.53112, -0.20167, 0.0),
    9: (1.3379, -0.38826, 0.34201, -0.035371, -0.051732, 0.09492, -0.037162, 0.0),
    10: (-9.2542, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (3.0, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-7.8185, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-3.2266, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.68, 0.327, 1.544),  # 1
    (7.141, -0.011, None),
    (0.0, 0.059, None),
    (2.675, 0.324, 1.544),
    (4.77, 0.241, None),  # 5
    (9.632, 0.317, 1.535),
    (-7.164, 0.321, None),
    (-0.802, 0.25, 1.65),
    (-2.308, 0.03, None),
    (1.518, 0.35, 1.535),  # 10
    (3.915, 0.175, None),
    (1.339, 0.97, 1.535),
    (1.776, 0.492, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.767, None),  # 15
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
