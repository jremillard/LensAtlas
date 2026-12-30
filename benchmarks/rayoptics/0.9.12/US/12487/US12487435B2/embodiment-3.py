"""Miniature camera lens, 5 elements, 3.1 mm, f/2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-3.7275, 0.74506, -1.5399, 7.0623, -19.317, 2.7233, 83.768, 1.8347, -632.22, 774.17),
    3: (-8.1135, 0.051893, -3.2037, 35.453, -235.66, 722.15, -234.83, -4808.3, 12522.0, -10022.0),
    4: (90.001, 0.012915, 1.1303, -5.3803, 13.344, 27.186, -163.61, 12.787, 885.6, -996.88),
    5: (35.161, 0.33041, -0.54459, 16.585, -105.52, 336.67, 462.78, -6832.3, 18830.0, -16511.0),
    6: (37.018, -0.31369, -0.16649, 2.4314, -16.93, 65.287, -124.91, -14.732, 623.1, -1031.3),
    7: (76.518, -0.23934, 0.062109, -0.90392, 7.1862, -27.194, 64.126, -85.359, 56.206, -13.834),
    8: (1.7178, -0.10098, -0.039912, 0.37193, -1.9136, 3.617, -1.8564, -1.2075, 1.5072, -0.40709),
    9: (-0.40734, 0.14367, -0.0022287, -0.082186, 0.23278, -0.17033, 0.055211, -0.032427, 0.019087, -0.0027883),
    10: (-0.29668, -0.002201, 0.03732, 0.0078394, -0.01308, 0.0043813, -0.00059274, 1.8982e-05, 2.2219e-06, -7.25e-08),
    11: (-23.663, -0.13614, 0.090109, -0.046887, 0.015196, -0.003039, 0.0003783, -2.967e-05, 1.3265e-06, -6.9e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.197, None),  # 1
    (0.886, 0.378, 1.545),
    (2.574, 0.055, None),
    (-41.434, 0.201, 1.681),
    (14.595, 0.26, None),  # 5
    (-3.938, 0.208, 1.671),
    (-7.888, 0.274, None),
    (-2.167, 0.514, 1.566),
    (-1.042, 0.418, None),
    (-1.88, 0.33, 1.545),  # 10
    (3.273, 0.333, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.3, None),  # 13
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
