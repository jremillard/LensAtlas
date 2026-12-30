"""Miniature camera lens, 5 elements, 4.9475 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.73137, 0.021043, -0.0021087, 0.014879, -0.01364, 0.0),
    2: (63.414, -0.0092536, 0.040018, -0.052746, 0.011953, 0.0),
    4: (0.0, -0.025029, 0.083666, -0.095937, 0.040994, 0.0),
    5: (6.3117, -0.033108, 0.064702, -0.064244, 0.033962, 0.0),
    6: (0.0, -0.067692, 0.064702, 0.055436, -0.027922, 0.0),
    7: (0.0, 0.029193, -0.1247, 0.077632, -0.018549, 0.0),
    8: (-33.044, 0.059958, -0.047098, -0.033764, 0.035789, -0.0087537),
    9: (-24.258, 0.040732, -0.034555, 0.0083201, -0.00066003, -1.1978e-05),
    10: (-4.493, -0.061268, 0.017272, -0.0039021, 0.00052804, -2.8354e-05),
    11: (-6.2953, -0.030681, 0.0054197, -0.00092536, 5.893e-05, -8.3315e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.649, 0.692, 1.534),  # 1
    (-17.857, 0.05, None),
    (0.0, 0.06, None),
    (-33.464, 0.4, 1.614),
    (3.069, 0.66, None),  # 5
    (5.521, 0.435, 1.534),
    (7.247, 0.324, None),
    (-2.864, 0.838, 1.614),
    (-3.554, 0.05, None),
    (2.093, 0.891, 1.534),  # 10
    (1.634, 0.3, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.709, None),  # 13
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
