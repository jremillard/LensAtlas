"""Wide-angle lens, 8 elements, 2.907 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.52274, 0.010247, 0.00027696, -8.3043e-05, -1.9425e-06, 6.5918e-07, -4.9372e-08, 1.578e-09),
    4: (-9.4799, 0.013694, -0.00063031, 0.00046388, -3.2404e-05, 3.1668e-07, 8.3961e-08, -4.6585e-09),
    5: (1.5569, 0.0083616, -0.0056819, 0.0022107, -0.00040934, 4.3925e-05, -2.9448e-06, 8.4213e-08),
    6: (-97.036, -0.018119, 0.001248, 0.00059065, -0.00021333, 3.2577e-05, -2.4368e-06, 7.4744e-08),
    9: (6.1645, -0.0054042, 0.00053088, -0.00016399, 5.1498e-05, -9.961e-06, 9.693e-07, -3.8653e-08),
    10: (-1.0018, -8.0577e-05, -0.00016366, 6.8304e-05, -1.9351e-05, 3.4987e-06, -3.3425e-07, 1.3007e-08),
    15: (-6.3743, 0.0008098, 6.9661e-05, -4.0093e-05, 8.9532e-06, -1.034e-06, 6.2087e-08, -1.5113e-09),
    16: (-54.53, -0.0086147, 0.0022111, -0.00043291, 5.8623e-05, -4.9779e-06, 2.3764e-07, -4.8267e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.827, 0.781, 1.8478),  # 1
    (2.514, 2.06, None),
    (-5.373, 1.116, 1.8514),
    (-4.144, 0.27, None),
    (-10.003, 0.6, 1.4959),  # 5
    (9.355, 0.1, None),
    (-28.308, 1.8, 2.0007),
    (-10.011, 0.1, None),
    (8.207, 2.193, 1.4959),
    (-3.488, 0.1, None),  # 10
    (7.002, 2.55, 1.497),
    (-3.48, 0.0, None),
    (-3.48, 0.594, 1.8052),
    (7.186, 0.932, None),
    (14.146, 1.277, 1.7738),  # 15
    (-8.646, 0.5, None),
    (0.0, 0.5, 1.5233),
    (0.0, 2.0, None),  # 18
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
