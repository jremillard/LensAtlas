"""Wide-angle lens, 7 elements, 1.324 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.066  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (147.0342, 9.0834e-05, -0.00024856, 1.8901e-05, -1.3436e-06, 9.4112e-09),
    4: (-0.8798, 0.015156, 0.00039523, 0.00013745, -0.00019255, 1.0019e-05),
    7: (94.4058, -0.0029865, 0.00049999, -0.0018662, -0.00015972, 0.00013146),
    8: (-100.21, 0.0034323, -0.0033855, -0.0070055, -0.0031314, 0.0035899),
    10: (2.5592, 0.0024037, -0.0069297, 0.010767, -0.014561, 0.0057377),
    11: (-0.8293, -0.065733, -0.022381, -0.03896, 0.012466, -0.0021671),
    12: (8.1224, -0.0077785, 0.00032616, 0.00069034, 8.425e-05, -3.2559e-05),
    13: (-10.9126, 0.00078084, 0.0018841, 7.0703e-05, -1.6101e-05, 4.3761e-06),
    14: (0.5766, 0.0084572, 0.0012717, 0.00062001, -0.00012475, 1.8944e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.0, 1.07, 1.8),  # 1
    (4.0, 2.75, None),
    (57.2, 0.85, 1.51),
    (1.5, 1.87, None),
    (11.7, 1.89, 1.92),  # 5
    (-6.8, 0.1, None),
    (-20.0, 0.75, 1.51),
    (11.0, 0.05, None),
    (0.0, 0.1, None),
    (3.6, 2.2, 1.54),  # 10
    (-1.3, 0.55, 1.64),
    (-15.0, 0.29, None),
    (4.0, 1.71, 1.54),
    (-3.8, 1.05, None),
    (0.0, 0.55, 1.52),  # 15
    (0.0, 0.1, None),
    (0.0, 0.4, 1.52),
    (0.0, 0.867894, None),  # 18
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
