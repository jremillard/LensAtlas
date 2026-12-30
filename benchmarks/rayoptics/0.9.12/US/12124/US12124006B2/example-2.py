"""Miniature camera lens, 6 elements, 2.28 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-90.0, 0.13053, -0.082904, 0.040334, -0.0142, 0.0034605, -0.0005666, 5.9426e-05, -3.61e-06, 9.6683e-08),
    2: (-1.0, 0.20359, -0.073308, -0.051449, 0.11765, -0.097312, 0.042284, -0.010206, 0.0013021, -6.8823e-05),
    3: (-6.5664, -0.019366, -0.039113, -0.26101, 0.81552, -1.689, 2.3788, -1.9536, 0.84392, -0.14952),
    4: (-36.6688, -0.0024776, -0.11831, 0.36879, -1.5315, 4.2764, -6.8273, 6.4964, -3.4333, 0.78616),
    5: (9.0356, 0.013456, -0.073764, 0.80322, -4.9028, 16.65, -32.48, 33.557, -14.279, 0.0),
    6: (0.2694, -0.10039, -0.052865, 0.46139, -2.5347, 7.2443, -12.404, 12.527, -6.8639, 1.5441),
    7: (34.7425, -0.36156, 0.24916, -0.58963, 0.86731, -1.171, 1.1514, -0.71599, 0.20785, 0.0),
    8: (-24.6884, -0.23514, 0.23998, -0.23127, 0.17896, -0.1038, 0.041598, -0.0092823, 0.0008076, 0.0),
    9: (-90.0, -0.047165, -0.028708, 0.18589, -0.2696, 0.21198, -0.10201, 0.030112, -0.0050122, 0.00036027),
    10: (-1.4265, 0.17016, -0.25492, 0.226, -0.14357, 0.064033, -0.018499, 0.0031985, -0.00029328, 1.0647e-05),
    11: (-14.5862, 0.019827, -0.050961, 0.028064, -0.0084312, 0.0014816, -0.00014734, 6.7219e-06, 2.2451e-08, -9.3918e-09),
    12: (-4.2299, -0.019569, -0.0059267, 0.0048249, -0.0014489, 0.00024669, -2.5778e-05, 1.6407e-06, -5.8518e-08, 8.9764e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.9962, 0.3641, 1.55),  # 1
    (4.1089, 0.8266, None),
    (2.7886, 0.28, 1.62),
    (6.7441, 0.1793, None),
    (5.6475, 0.6628, 1.55),  # 5
    (-2.9074, 0.3661, None),
    (-39.9687, 0.28, 1.67),
    (3.8128, 0.1, None),
    (140.0905, 1.5871, 1.55),
    (-0.9066, 0.03, None),  # 10
    (1.726, 0.5, 1.65),
    (0.7292, 0.7049, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5648, None),  # 14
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
