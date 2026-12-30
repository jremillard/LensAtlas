"""Projection lens, 7 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (0.0, -0.039105, 0.17217, -0.61172, 1.0376, -0.076001, -0.90619, -0.56833, 0.60589, 1.3695, 0.4157, -1.7734, 0.21689),
    4: (0.0, -0.019138, -0.25451, 0.54005, -0.93507, 0.078749, 0.90565, 0.18419, -1.7284, -2.2616, 2.0639, 8.6452, -8.8594),
    14: (0.0, 0.0, -0.018829, -0.090656, 0.0051486, -0.0027515, -0.033345, -0.042242, 0.012658, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.0, 0.011233, -0.068991, -0.065641, 0.064661, -0.043443, -0.039083, 0.023082, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.192, 0.09, 1.5163),  # 1
    (0.956, 0.31, None),
    (2.123, 0.13, 1.491),
    (0.929, 1.19, None),
    (0.0, 0.18, None),  # 5
    (1.843, 0.27, 1.7234),
    (-8.169, 1.29, None),
    (-1.022, 0.06, 1.7847),
    (3.347, 0.03, None),
    (5.695, 0.45, 1.6031),  # 10
    (-1.23, 0.12, None),
    (2.407, 0.55, 1.4875),
    (-1.988, 0.01, None),
    (1.858, 0.26, 1.491),
    (4.989, 0.57, None),  # 15
    (0.0, 1.54, 1.5163),
    (0.0, -0.01438669, None),  # 17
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
