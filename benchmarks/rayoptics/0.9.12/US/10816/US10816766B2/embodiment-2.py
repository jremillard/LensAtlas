"""Miniature camera lens, 6 elements, 4.301 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.48424, -0.009724697, 0.00643229, -0.014337536, 0.013142226, -0.009123083, 0.003418332, -0.000802181),
    2: (1.0752, -0.005961071, -0.010891846, 0.001214623, -0.002515973, -0.013001004, 0.00725798, -0.003406199),
    3: (-21.616, 0.013519457, -0.034892051, 0.001581024, 0.035138193, -0.07384995, 0.031997782, -0.003308671),
    4: (-0.45323, -0.058038389, -0.029720544, -0.035003017, 0.059952828, -0.066779128, 0.028584481, -0.000503638),
    5: (0.0, -0.067501665, -0.034645078, -0.052356151, -0.002814502, 0.028293174, 0.00263992, -0.003240837),
    6: (0.0, -0.033093803, 0.044132362, -0.14409767, 0.15167164, -0.08627673, 0.022271829, 0.001044715),
    7: (3.9609, -0.048171686, 0.043561288, 0.071166731, -0.057867191, -0.011201432, 0.021965291, -0.003309662),
    8: (-0.34624, 0.016867292, -0.037120467, 0.060950025, -0.037172093, 0.01782299, -0.003081811, -5.07273e-05),
    9: (-6.9033, 0.017455814, -0.19850846, 0.3630793, -0.43029673, 0.30189129, -0.11178126, 0.016614828),
    10: (6.2688, -0.17269288, 0.23819092, -0.25728957, 0.17134048, -0.063731484, 0.0124, -0.000986),
    11: (-21.042, -0.17269288, 0.031742281, -0.002217256, -0.000281071, 1.27e-05, 7.61e-06, -6.87e-07),
    12: (-4.1628, -0.10864802, 0.016229825, -0.003019411, 0.000316908, -1.73e-05, 4.44e-07, -5.89e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.944, 0.747, 1.7095),  # 1
    (2.83, 0.178, None),
    (4.116, 0.383, 1.514),
    (10.68, 0.169, None),
    (-1524.077, 0.216, 1.8221),  # 5
    (-1524.154, 0.25, None),
    (-2.881, 0.54, 1.53),
    (-1.468, 0.082, None),
    (-1.74, 0.25, 1.614),
    (-6.59, 0.23, None),  # 10
    (2.119, 1.312, 1.5524),
    (2.02383, 0.487, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.467, None),  # 14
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
