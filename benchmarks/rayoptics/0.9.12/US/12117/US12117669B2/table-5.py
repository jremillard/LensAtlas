"""Wide-angle lens, 4 elements, 2.06 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (11.3704, -0.010832, -0.00045643, -4.2432e-05, 7.0834e-06, -1.2673e-05, -2.7764e-06, -7.4491e-06, -1.4842e-06, -4.0384e-06),
    2: (-90.0, -0.061937, -0.0013411, 0.00015837, 9.8083e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-43.0159, -0.13595, -0.010762, 0.0015877, 0.00063451, 1.9148e-05, -2.7342e-05, -1.1491e-05, 7.4352e-06, -8.3276e-07),
    4: (-2.0933, -0.15241, -0.010642, 0.001925, -0.0005569, -0.00011988, -2.5422e-05, 3.799e-05, -1.1296e-06, 4.8428e-06),
    5: (6.7198, 0.14169, -0.0080331, 0.0017996, 0.00031029, 3.8363e-05, -0.00018697, 0.00013603, -4.2682e-05, 6.3823e-06),
    6: (-0.9489, 0.18042, 0.014028, 0.017877, 0.00080918, 0.00021263, -6.5535e-05, 3.0236e-05, 4.0484e-05, -8.0132e-06),
    7: (-1.334, -1.087, 0.11244, -0.019674, 0.010338, -0.0023093, -0.0016597, -0.0018806, -0.00087049, -0.00037892),
    8: (-3.0175, -1.0778, 0.11696, -0.048774, 0.018131, -0.0079999, -0.00049231, -0.0028944, -0.00086913, -0.0004296),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.1191, 0.4147, 1.55),  # 1
    (207.2, 0.1967, None),
    (3.192, 0.28, 1.67),
    (3.318, 0.1388, None),
    (-4.1071, 0.9834, 1.55),  # 5
    (-0.7378, 0.042, None),
    (1.2756, 0.42, 1.64),
    (0.5664, 0.5282, None),
    (0.0, 0.294, 1.52),
    (0.0, 0.2943, None),  # 10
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
