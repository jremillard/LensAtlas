"""Camera lens, 6 elements, 4.63 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (-1.0, 0.0077486443, 0.0012716555, -0.0004333643, -0.00021760088, -2.5513301e-05, -7.5523981e-06, -2.2859767e-05, 1.6889624e-05),
    7: (-1.0, 0.0026789274, -0.0010103058, -0.00057293572, 0.00019851144, -0.00014341074, -1.6766734e-06, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -0.0062026828, 0.0027236052, -0.00030511802, -0.0001717942, -3.0608921e-05, 1.8431415e-05, -2.0068488e-06, 1.4573847e-07),
    10: (-1.0, -0.0011390821, -0.0011756415, -0.00091406236, -0.0004886507, -4.9534555e-05, 0.00015848561, 0.0, 0.0),
    11: (-1.0, -0.0017517292, 0.0001399276, 0.00045056149, -0.0013115059, -0.00052267657, 0.00039550621, 0.0, 0.0),
    12: (-1.0, -0.002285883, 0.0013920545, -0.0019586408, -0.00072439547, -1.49112e-05, 0.00015513427, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-15.0107, 1.00005, 1.5891),  # 1
    (3.0422, 1.68716, None),
    (7.9319, 3.00019, 1.883),
    (-5.4959, 2e-05, None),
    (0.0, 0.7, None),  # 5
    (-3.6033, 0.7, 1.6336),
    (13.3327, 0.15, None),
    (3.8015, 2.30004, 1.5339),
    (-4.3179, 0.2, None),
    (-10000.0, 1.80007, 1.5339),  # 10
    (-11.8194, 0.50036, None),
    (-9.2974, 0.70002, 1.6336),
    (0.0, 2.6, None),
    (0.0, 1.5, 1.5168),
    (0.0, 0.35643, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
