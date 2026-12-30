"""Miniature camera lens, 3 elements, 3.5 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.21222, 0.025445, 0.051251, -0.059334, 0.16782, -0.054255, -0.059734, 0.0),
    4: (5.3302, 0.040186, -0.15845, 0.55845, 0.011682, -3.4101, 5.9938, 0.0),
    5: (-50.0, -0.13696, 0.10524, -0.28614, 0.079964, -0.82943, 2.2925, -1.9808),
    6: (50.0, -0.10949, 0.096865, -0.068514, -0.03722, -0.0013706, 0.09203, -0.051516),
    7: (-23.734, -0.17456, 0.040097, 0.0019614, 0.0025368, -0.00027152, -0.00053792, 9.3865e-05),
    8: (-5.3229, -0.10922, 0.025954, -0.011196, 0.0021171, 0.00015579, -0.00012433, 1.5264e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (0.0, -0.23, None),
    (1.104, 0.78, 1.5691),
    (1.904, 0.53, None),
    (-97.431, 0.3, 1.8136),  # 5
    (-87.147, 0.53, None),
    (5.206, 0.73, 1.5831),
    (2.638, 0.18, None),
    (0.0, 0.15, 1.5163),
    (0.0, 0.1, None),  # 10
    (0.0, 0.5, 1.4714),
    (0.0, 0.09, None),  # 12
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
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
