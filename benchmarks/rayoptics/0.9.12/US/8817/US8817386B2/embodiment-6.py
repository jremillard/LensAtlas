"""Miniature camera lens, 4 elements, 4.39 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.799511, 0.0162192, 0.0642237, -0.242847, 0.60673, -0.9481, 0.780038, -0.263751),
    3: (16.4966, 0.0159855, -0.0237619, -0.080452, 0.287713, -0.943926, 1.14564, -0.457426),
    4: (99.0, 0.0396919, 0.00474766, -0.0769725, 0.444193, -1.54938, 1.92714, -0.784276),
    5: (-22.2211, 0.187692, -0.0528384, -0.113127, 0.849552, -1.63419, 1.37236, -0.330834),
    7: (5.40844, -0.171124, 0.363219, -1.13086, 2.20727, -2.34596, 1.4215, -0.406369),
    8: (-32.8983, -0.37168, 0.40469, -0.355816, 0.151518, 0.0466882, -0.0500681, 0.00770892),
    9: (-6.4367, -0.250431, 0.0746975, -0.00722014, 0.000216555, -1.03981e-05, -1.80065e-05, 3.54094e-06),
    10: (-4.56232, -0.179316, 0.0736183, -0.0238154, 0.00422522, -9.61302e-05, -9.88147e-05, 1.20098e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.267, None),  # 1
    (1.49284, 0.945, 1.544),
    (-7.848, 0.036, None),
    (-19.5546, 0.25, 1.634),
    (2.70359, 0.234, None),  # 5
    (0.0, 0.29, None),
    (-2.72907, 0.512, 1.634),
    (-2.85896, 0.652, None),
    (1.66599, 0.492, 1.544),
    (1.32334, 0.5, None),  # 10
    (0.0, 0.3, 1.516),
    (0.0, 0.653, None),  # 12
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
