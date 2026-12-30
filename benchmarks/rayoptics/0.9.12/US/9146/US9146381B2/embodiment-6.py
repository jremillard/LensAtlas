"""Miniature camera lens, 6 elements, 4.63 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-4.4009, 0.12713, -0.023463, -0.052214, 0.12952, -0.13096, 0.039156, -4.3834e-13),
    3: (-50.0, 0.0096975, -0.081348, 0.24233, -0.47718, 0.37614, -0.1111, 3.8441e-13),
    4: (-13.448, 0.10942, -0.18402, 0.34788, -0.56569, 0.46527, -0.13348, -1.1176e-12),
    5: (-50.0, 0.15589, -0.15141, 0.2173, -0.24966, 0.18162, -0.044883, 2.7052e-12),
    6: (3.1408, -0.04871, -0.12065, 0.0094471, 0.25827, -0.51584, 0.40225, -0.11628),
    7: (-5.9395, 0.05879, -0.36903, 0.43764, -0.30125, 0.10954, -0.01776, 0.002326),
    8: (-2.0297, 0.053356, -0.2613, 0.29938, -0.13986, 0.011708, 0.010243, -0.0022981),
    9: (2.3992, -0.03415, -0.046799, 0.06493, -0.02904, 0.0040778, -0.00011033, 5.2446e-05),
    10: (48.59, 0.02693, -0.056796, 0.016438, -0.00018001, 0.00014633, -0.00040502, 7.7797e-05),
    11: (-12.406, -0.056048, 0.044964, -0.049964, 0.026628, -0.0060673, 0.00055184, -1.0924e-05),
    12: (-1.0, -0.15352, 0.048779, -0.0091526, 0.0027395, -0.00070473, 8.8788e-05, -4.2126e-06),
    13: (-6.2112, -0.069275, 0.02546, -0.0062621, 0.00094408, -8.6709e-05, 4.5187e-06, -1.0457e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.221, None),  # 1
    (1.625, 0.544, 1.514),
    (31.52, 0.227, None),
    (-3.105, 0.22, 1.633),
    (-317.306, 0.322, None),  # 5
    (4.403, 0.328, 1.583),
    (7.817, 0.112, None),
    (7.516, 0.431, 1.514),
    (6.632, 0.587, None),
    (100.0, 0.643, 1.514),  # 10
    (-2.015, 0.335, None),
    (100.0, 0.616, 1.514),
    (1.348, 0.6, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.207, None),  # 15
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
