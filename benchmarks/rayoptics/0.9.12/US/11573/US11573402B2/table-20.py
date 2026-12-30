"""Miniature camera lens, 6 elements, 4.57 mm, f/1.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.2636, 0.16988, -0.12319, 0.14146, -0.15883, 0.16685, -0.13665, 0.071983, -0.020275, 0.0020109),
    2: (0.7654, -0.080556, 0.12528, -0.26226, 0.58063, -0.91209, 0.88779, -0.50677, 0.15382, -0.019106),
    3: (72.8264, -0.139, 0.23263, -0.24502, 0.4172, -0.80547, 1.0244, -0.7419, 0.28143, -0.043645),
    4: (3.0799, -0.095823, 0.30933, -0.77152, 2.091, -3.8467, 4.3071, -2.6895, 0.79272, -0.057494),
    5: (70.8384, -0.10449, 0.16657, -0.82175, 2.5564, -5.152, 6.4792, -4.8824, 2.0, -0.33625),
    6: (0.0, -0.16719, 0.18439, -0.32907, 0.29304, 0.034214, -0.4556, 0.53406, -0.26851, 0.050828),
    7: (0.0, -0.24925, 0.15197, -0.082762, -0.012565, 0.11502, -0.22461, 0.233, -0.1146, 0.02086),
    8: (-25.3385, -0.19238, 0.082614, -0.05191, 0.098666, -0.16006, 0.14254, -0.067524, 0.016239, -0.0015597),
    9: (0.0, -0.014399, -0.11343, 0.20742, -0.28297, 0.24548, -0.13361, 0.043701, -0.0077183, 0.00056039),
    10: (-1.3969, 0.028764, -0.049831, 0.073889, -0.076005, 0.046159, -0.015911, 0.0030821, -0.00031345, 1.3022e-05),
    11: (-0.6648, -0.27074, 0.2393, -0.14162, 0.056856, -0.014629, 0.002369, -0.00023403, 1.2909e-05, -3.0519e-07),
    12: (-17.578, -0.099994, 0.052989, -0.018178, 0.0034886, -0.00027169, -2.4762e-05, 7.3535e-06, -6.0197e-07, 1.7428e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6637, 0.7309, 1.55),  # 1
    (6.7498, 0.1087, None),
    (12.2803, 0.232, 1.67),
    (4.14, 0.3146, None),
    (18.3563, 0.4768, 1.55),  # 5
    (32.718, 0.154, None),
    (12.3721, 0.26, 1.67),
    (13.4802, 0.3889, None),
    (-72.5486, 0.4993, 1.55),
    (-2.3172, 0.6155, None),  # 10
    (-5.5388, 0.4657, 1.54),
    (1.934, 0.5658, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.2199, None),  # 14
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
