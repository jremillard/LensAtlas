"""Miniature camera lens, 6 elements, 3.52 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-6.7166, 0.08153, 0.10565, -0.45296, 0.67163, -0.4607, 0.0, 0.0),
    3: (-10.0, -0.38605, 1.1596, -2.2921, 2.1674, -1.0101, 0.0, 0.0),
    4: (-1.257, -0.59697, 1.3367, -2.3606, 1.9796, -0.98687, 0.0, 0.0),
    5: (-2.8208, -0.29181, 0.28249, -0.036822, -0.82935, 0.77121, -0.2012, 0.0),
    6: (-10.0, -0.16931, -0.056885, 0.10048, -0.029555, -0.25733, 0.21533, 0.0),
    7: (0.71392, -0.18959, -0.086594, 0.083035, -0.045434, 0.043156, 0.0059456, 0.0),
    8: (-1.2981, -0.1455, -0.0091001, 0.47752, -0.76817, 0.63246, -0.19163, 0.0),
    9: (0.23128, -0.3056, 0.3819, -0.20567, 0.099605, -0.044202, 0.017793, 0.0),
    10: (-7.6867, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (3.0, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-10.0, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-2.1901, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.142, None),  # 1
    (1.932, 0.392, 1.535),
    (3.191, 0.073, None),
    (1.514, 0.24, 1.535),
    (1.746, 0.205, None),  # 5
    (9.733, 0.47, 1.544),
    (-3.637, 0.236, None),
    (-1.016, 0.305, 1.65),
    (-2.311, 0.05, None),
    (1.97, 0.295, 1.544),  # 10
    (4.229, 0.233, None),
    (1.868, 1.117, 1.535),
    (1.673, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.413, None),  # 15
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
