"""Miniature camera lens, 6 elements, 4.264 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.49589, -0.008849025, 0.007172509, -0.012564608, 0.011584614, -0.008506016, 0.002294231, -0.000523952),
    2: (0.88542, -0.00346921, 0.000267069, 0.004441779, -0.002842966, -0.012009454, 0.007020315, -0.001156761),
    3: (-20.209, 0.020295673, -0.02450289, 0.007111147, 0.032386362, -0.065973131, 0.029149158, -0.001630414),
    4: (19.732, -0.034945837, -0.022731147, -0.041913134, 0.061490149, -0.068907055, 0.027600853, -0.001282948),
    5: (-5.9106e+39, -0.05548951, -0.039424031, -0.063071427, -0.004079637, 0.0278766, 0.002440314, -0.002686527),
    6: (57974000.0, -0.027141258, 0.047308296, -0.14574465, 0.15299508, -0.086876842, 0.022436831, 0.00024383),
    7: (3.1232, -0.031390062, 0.04599055, 0.07238126, -0.056931867, -0.011075875, 0.020879023, -0.004067676),
    8: (-0.34907, 0.018615386, -0.041407843, 0.058559491, -0.036255355, 0.015310336, -0.002484664, 1.00595e-06),
    9: (-10.017, 0.057619706, -0.21412436, 0.36676091, -0.4372628, 0.3051574, -0.10987536, 0.015684015),
    10: (-216.21, -0.15334274, 0.24749036, -0.26152502, 0.17090366, -0.063627393, 0.0123, -0.00097),
    11: (-16.864, -0.15334274, 0.030873491, -0.002217249, -0.000279403, 1.39e-05, 7.47e-06, -6.7e-07),
    12: (-8.2883, -0.10216378, 0.016267978, -0.002968541, 0.00032627, -1.69e-05, 3.74e-07, -1.56e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.886, 0.342, 2.0888),  # 1
    (2.309, 0.275, None),
    (4.588, 0.485, 1.4978),
    (15.04, 0.24, None),
    (9942.82, 0.256, 1.69),  # 5
    (9944.355, 0.231, None),
    (-2.734, 0.426, 2.0622),
    (-1.897, 0.078, None),
    (-1.804, 0.258, 1.6118),
    (-5.52, 0.317, None),  # 10
    (2.2, 0.805, 1.5088),
    (2.434761, 0.757, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.742, None),  # 14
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
