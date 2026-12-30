"""Camera lens, 7 elements, 3.32 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.061743, -0.0024007, -0.00029765, -2.439e-05, -1.9528e-05),
    9: (-9.8752, 0.011954, -0.0073793, 0.0011236, -7.0377e-05),
    10: (-33.385, -0.012211, -0.00026904, 0.00058774, -6.086e-05),
    11: (0.55242, -0.018889, -0.0029707, 0.0015675, -0.00019462),
    12: (23.57, 0.032261, -0.012069, 0.0022846, -0.00016979),
    13: (2.7339, 0.022043, -0.0033001, 0.0005663, -2.6083e-05),
    14: (13.661, -0.0096564, -0.0024299, 0.00059171, -5.3941e-05),
    15: (13.526, -0.014778, 0.0001214, 0.00012956, -1.9478e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.597, 0.821, 1.773),  # 1
    (3.692, 2.973, None),
    (-3.638, 1.86, 1.517),
    (-7.402, 0.2, None),
    (8.611, 3.996, 1.804),  # 5
    (-8.611, 0.1, None),
    (0.0, 0.1, None),
    (5.822, 2.0, 1.5365),
    (-3.793, 0.08, None),
    (-6.603, 0.522, 1.6397),  # 10
    (3.205, 0.481, None),
    (13.195, 1.38, 1.5365),
    (-5.208, 0.692, None),
    (12.366, 0.684, 1.5365),
    (10.894, 0.384, None),  # 15
    (0.0, 0.4, 1.517),
    (0.0, 1.8, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.116, None),  # 19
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
