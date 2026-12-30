"""Miniature camera lens, 6 elements, 4.23 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.020993, 0.00453, 0.019758, -0.039933, -0.010934, 0.090967, -0.066853, 0.0),
    3: (0.0, -0.030765, 0.14259, -0.1611, 0.026561, 0.054173, -0.043766, 0.0),
    4: (-38.993, -0.061571, 0.079731, 0.046862, -0.16832, 0.057237, 0.018332, 0.0),
    5: (-5.4696, 0.0099413, 0.021949, 0.15909, -0.29736, 0.18063, -0.017565, 0.0),
    6: (0.0, -0.0091727, -0.048493, 0.0033321, 0.069332, 0.0065978, -0.0061173, 0.0),
    7: (-55.276, -0.030678, -0.063997, 0.02785, 0.012766, 0.032965, 0.013085, 0.0),
    8: (0.0, -0.052358, -0.10926, 0.074593, -0.033805, 0.035276, 0.063378, -0.054731),
    9: (17.864, -0.15021, -0.0024979, 0.030604, 0.031164, -0.012319, -0.0015182, -9.6178e-05),
    10: (-6.3356, -0.042216, -0.023669, 0.10041, -0.048129, -0.00015718, 0.0052758, -0.001645),
    11: (-0.68591, 0.11267, -0.037552, 0.029116, 0.0089581, -0.0047844, -0.0037455, 0.0012883),
    12: (-5.1389, -0.16973, 0.092199, -0.065655, 0.038567, -0.01222, 0.0019055, -0.00011639),
    13: (-4.585, -0.084558, 0.030662, -0.013645, 0.0044273, -0.00091078, 0.00010201, -4.5544e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.319, None),  # 1
    (1.609, 0.577, 1.535),
    (-23.114, 0.055, None),
    (2.92, 0.25, 1.636),
    (1.354, 0.302, None),  # 5
    (20.573, 0.341, 1.535),
    (-4.652, 0.294, None),
    (-2.455, 0.25, 1.535),
    (-6.911, 0.141, None),
    (-1.311, 0.27, 1.636),  # 10
    (-1.361, 0.03, None),
    (2.355, 1.0, 1.535),
    (2.589, 0.293, None),
    (0.0, 0.21, 1.517),
    (0.0, 1.063, None),  # 15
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
