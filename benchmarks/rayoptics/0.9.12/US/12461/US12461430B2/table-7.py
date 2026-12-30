"""Miniature camera lens, 6 elements, 3.98 mm, f/2.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0074, -0.0038124, -0.0040536, -0.0016862, -0.00048782, -0.00015085, -2.7802e-05, -1.4428e-05, -1.0355e-07, -3.3779e-06),
    2: (90.0, -0.016132, -0.0048945, -0.0011293, -0.00021444, -7.7737e-05, -6.5722e-05, -5.9534e-05, -5.491e-05, -4.4354e-05),
    3: (9.152, 0.043423, 0.002998, 0.00075809, 0.00023997, 4.6166e-05, 1.6359e-05, 1.1465e-05, 1.1769e-05, 1.285e-05),
    4: (-90.0, 0.035703, 0.0022862, 0.00033699, 3.8816e-05, 4.7382e-06, -1.6383e-05, -3.1138e-07, -7.5406e-06, 1.0616e-06),
    5: (88.9701, -0.11512, -0.0036802, -0.00012295, -2.0678e-05, -2.6415e-05, -5.8959e-06, -1.9578e-05, 5.8511e-06, -6.3647e-06),
    6: (-90.0, -0.1392, 0.0038114, 0.0022628, 7.5209e-05, 0.00014699, -1.7081e-05, 4.2878e-06, -1.4785e-06, -6.8419e-07),
    7: (-24.6372, -0.063761, 0.026516, -0.0078205, -0.00095786, 0.001485, -0.00012105, 3.1662e-05, 9.745e-08, -1.2193e-06),
    8: (-1.0833, 0.78381, -0.063912, -0.0073406, -0.0056085, 0.0081283, -0.0042558, 0.0020157, 2.9146e-05, 0.00094987),
    9: (90.0, -0.43042, 0.077505, -0.014891, 0.0083824, -0.00082498, -0.0012451, 0.0014659, -0.0019894, 0.0010686),
    10: (12.631, -0.20988, 0.13077, -0.028844, 0.0097391, 0.00059807, 0.0002026, -0.00075642, -0.0012243, 0.00057743),
    11: (-29.2451, -0.018482, 0.14198, -0.057202, 0.0058015, 0.0056017, -0.0082008, 0.0051109, -0.00097492, -0.00073773),
    12: (-0.4793, -1.9995, 0.34512, -0.0082659, -0.0065087, 0.027422, -0.0074687, 0.0075221, -0.011668, 0.0056433),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3742, 0.4908, 1.55),  # 1
    (15.8644, 0.1607, None),
    (-6.8755, 0.23, 1.67),
    (9.9807, 0.3959, None),
    (-8.4844, 0.3325, 1.64),  # 5
    (-17.5613, 0.4, None),
    (-2.2426, 0.58, 1.55),
    (-0.9091, 0.06, None),
    (74.8991, 0.41, 1.55),
    (-7.1842, 0.0829, None),  # 10
    (-1.5932, 0.43, 1.54),
    (3.0199, 0.5258, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5341, None),  # 14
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
