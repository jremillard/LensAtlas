"""Miniature camera lens, 6 elements, 4.356 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.3085377, -0.007570584, 0.04890039, -0.1752522, 0.4452969, -0.6264332, 0.3919563, 0.006030987, -0.08588705),
    3: (5.264315, 0.005465748, -0.09269472, 0.150055, -0.3124034, 0.3604338, -0.260248, 0.1151428, -0.05174344),
    4: (9.07891, 0.03394781, -0.4979112, 1.526997, -3.584034, 4.984825, -3.878992, 1.416695, -0.146361),
    5: (-41.12633, 0.08178875, -0.4078194, 1.652141, -3.799419, 4.921225, -3.504389, 1.241088, -0.1673115),
    6: (-6.709908, -0.0250397, -0.08393308, -0.2107402, 0.8695287, -1.169459, 0.8394464, -0.2801309, 0.02062801),
    7: (-38.3281, -0.1194417, 0.5921169, -2.412483, 4.930572, -5.873903, 4.189869, -1.742016, 0.3608631),
    8: (48.18172, 0.06354787, -0.2900617, 0.3198083, -0.2848727, 0.3025874, -0.2063256, 0.04385837, 0.00179271),
    9: (-19.49797, 0.06326892, -0.2394112, -0.100287, 0.4432884, -0.3311444, 0.1740103, -0.08109733, 0.01698732),
    10: (30.90189, 0.06266985, -0.1741147, -0.0002390268, 0.06488639, -0.002910872, -0.01006659, 0.0003526014, 0.0005456671),
    11: (-6.511843, -0.002026717, -0.03565721, -0.05443728, 0.0280918, 0.01430033, -0.006339921, -0.001061793, 0.0004506182),
    12: (-4.236122, -0.002456299, -0.4431752, 0.2804292, -0.01299963, -0.04369352, 0.02224311, -0.005498605, 0.0005630022),
    13: (-4.623014, -0.0200858, -0.2136047, 0.2027794, -0.07408671, 0.002473803, 0.007220409, -0.002403002, 0.0002535156),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.149, None),  # 1
    (1.7448, 0.609, 1.53391),
    (6.0663, 0.234, None),
    (7.2212, 0.35, 1.63351),
    (2.5927, 0.108, None),  # 5
    (3.8231, 0.356, 1.53391),
    (12.0343, 0.397, None),
    (-16.7344, 0.4, 1.54488),
    (-3.4533, 0.22, None),
    (13.9817, 0.4, 1.63351),  # 10
    (12.7063, 0.464, None),
    (2.7467, 0.542, 1.53391),
    (1.2061, 0.7, None),
    (0.0, 0.11, 1.51633),
    (0.0, 0.168, None),  # 15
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
