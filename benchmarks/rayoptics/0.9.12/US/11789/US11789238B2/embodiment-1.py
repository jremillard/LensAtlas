"""Miniature camera lens, 7 elements, 5.36 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.8896, 0.019981, -0.013049, 0.064247, -0.15748, 0.23501, -0.21705, 0.12008, -0.036519, 0.0046596),
    2: (8.5098, -0.029461, 0.14228, -0.27068, 0.35977, -0.38123, 0.31856, -0.18489, 0.061984, -0.0087877),
    3: (11.8678, -0.04926, 0.21637, -0.40965, 0.55276, -0.55842, 0.43458, -0.2417, 0.080757, -0.011643),
    4: (1.2599, -0.043274, 0.1504, -0.26522, 0.55414, -0.99015, 1.3562, -1.1846, 0.55418, -0.10449),
    5: (3.1692, -0.016951, 0.099301, -0.087505, 0.22233, -0.36984, 0.48093, -0.40545, 0.17787, -0.028949),
    6: (6.5846, -0.019895, 0.01727, 0.31139, -1.3909, 3.866, -6.5184, 6.578, -3.6309, 0.8471),
    7: (2.4719, -0.11424, -0.0036018, 0.080152, -0.24922, 0.46736, -0.5673, 0.45909, -0.22859, 0.052945),
    8: (-19.4376, -0.097608, -0.0025186, -0.093522, 0.35023, -0.7498, 0.93474, -0.66651, 0.24852, -0.03641),
    9: (-84.9482, -0.074936, -0.2477, 1.0808, -3.2266, 5.8865, -6.7553, 4.7039, -1.8115, 0.29622),
    10: (-66.2806, -0.085988, -0.038878, 0.16135, -0.34941, 0.4334, -0.33496, 0.15627, -0.038969, 0.0039195),
    11: (-38.6058, -0.068509, -0.15564, 0.2005, -0.11528, -0.058955, 0.14805, -0.1022, 0.031909, -0.0037916),
    12: (3.3011, 0.020941, -0.17321, 0.23856, -0.21897, 0.13696, -0.054778, 0.013278, -0.0017768, 0.00010073),
    13: (-12.7963, -0.072339, 0.015572, 0.00565, -0.00335, 0.00074781, -9.3174e-05, 6.7548e-06, -2.6305e-07, 4.1664e-09),
    14: (-23.851, -0.065782, 0.02685, -0.0088525, 0.0022294, -0.00041599, 5.3713e-05, -4.3917e-06, 1.9999e-07, -3.7909e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7054, 0.7481, 1.547),  # 1
    (14.6455, 0.0405, None),
    (13.4741, 0.24, 1.668),
    (3.4533, 0.1505, None),
    (5.1017, 0.3862, 1.547),  # 5
    (6.8618, 0.2207, None),
    (8.0116, 0.29, 1.646),
    (10.1331, 0.3686, None),
    (-5.5197, 0.2639, 1.668),
    (-4.409, 0.4442, None),  # 10
    (-4.3136, 0.3427, 1.547),
    (-4.5362, 0.6248, None),
    (-5.628, 0.5922, 1.537),
    (4.8115, 0.2769, None),
    (0.0, 0.11, 1.517),  # 15
    (0.0, 0.4, None),  # 16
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
