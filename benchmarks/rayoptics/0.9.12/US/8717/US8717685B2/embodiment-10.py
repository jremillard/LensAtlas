"""Miniature camera lens, 6 elements, 3.59 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.16819, 0.010743, 0.0063634, 0.026209, -0.039615, 0.022328, 0.0, 0.0),
    3: (-1.0, -0.04828, 0.26828, -0.45132, 0.35558, -0.10783, 0.0, 0.0),
    4: (-30.0, -0.021656, 0.052325, -0.074965, -0.057995, 0.056431, 0.0, 0.0),
    5: (-8.1963, 0.04612, -0.038797, 0.018738, -0.040106, 0.0064676, 0.018672, 0.0),
    6: (-17.237, -0.070088, 0.015342, -0.021693, -0.044391, 0.0521, -0.0042578, 0.0),
    7: (-17.725, -0.10452, -0.086549, 0.041746, 0.080877, -0.080933, 0.020594, 0.0),
    8: (-5.833, -0.057837, -0.28197, 0.75018, -0.64928, 0.2672, -0.046054, 0.0),
    9: (-0.6481, -0.066907, 0.020149, 0.23062, -0.23437, 0.099447, -0.015996, 0.0),
    10: (-8.8408, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (1.6082, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-22.142, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-4.6401, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.154, None),  # 1
    (2.162, 0.39, 1.566),
    (-95.465, 0.1, None),
    (2.374, 0.24, 1.607),
    (1.404, 0.358, None),  # 5
    (9.205, 0.679, 1.592),
    (-4.399, 0.208, None),
    (-1.036, 0.25, 1.64),
    (-1.812, 0.05, None),
    (1.266, 0.3, 1.535),  # 10
    (3.759, 0.65, None),
    (2.422, 0.375, 1.535),
    (1.25, 0.492, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.307, None),  # 15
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
