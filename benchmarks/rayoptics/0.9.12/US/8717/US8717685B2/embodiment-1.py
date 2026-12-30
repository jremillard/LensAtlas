"""Miniature camera lens, 6 elements, 3.56 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.21079, 0.011451, 0.025687, -0.034983, 0.057943, -0.032893, 0.0, 0.0),
    3: (-20.037, -0.049813, 0.11639, -0.17157, 0.1757, -0.10031, 0.0, 0.0),
    4: (-18.924, -0.11623, -0.01899, -0.02199, 0.080253, -0.11313, 0.0, 0.0),
    5: (-7.1419, -0.045882, -0.039525, 0.06796, -0.054911, -0.022726, 0.021569, 0.0),
    6: (-23.33, -0.043962, 0.010225, -0.042057, -0.040466, 0.058692, -0.012196, 0.0),
    7: (-30.0, -0.11995, -0.054695, 0.022178, 0.070465, -0.079291, 0.025661, 0.0),
    8: (-6.5178, -0.041008, -0.27085, 0.7379, -0.64881, 0.26964, -0.046606, 0.0),
    9: (-0.61771, -0.060885, -0.017442, 0.26993, -0.2377, 0.091232, -0.013824, 0.0),
    10: (-9.3057, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (1.8663, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-10.5, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-3.46, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.246, None),  # 1
    (1.949, 0.446, 1.544),
    (7.862, 0.23, None),
    (2.226, 0.24, 1.64),
    (1.475, 0.261, None),  # 5
    (7.009, 0.618, 1.544),
    (-3.634, 0.173, None),
    (-1.098, 0.25, 1.64),
    (-1.9, 0.05, None),
    (1.338, 0.3, 1.544),  # 10
    (3.688, 0.58, None),
    (2.241, 0.442, 1.544),
    (1.233, 0.492, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.401, None),  # 15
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
