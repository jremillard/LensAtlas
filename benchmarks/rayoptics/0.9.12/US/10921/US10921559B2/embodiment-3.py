"""Miniature camera lens, 5 elements, 4.14 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-1.3426, 0.0067247, 0.0022076, -0.0016798, 0.00027553, 9.4448e-05, -2.7914e-05, -1.0213e-05, 0.0, 0.0),
    3: (0.0, -0.00043739, -0.0080688, 0.0049547, -0.0024407, 0.00021139, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -0.011094, -0.049746, 0.059116, -0.051933, 0.024005, -0.0060692, 0.00058357, 0.0, 0.0),
    5: (10.5835, -0.037454, 0.027812, -0.046799, 0.032292, -0.014765, 0.0037005, -0.00038599, 0.0, 0.0),
    6: (0.0, -0.11469, 0.12279, -0.10802, 0.056497, -0.016671, 0.0018572, 0.0, 0.0, 0.0),
    7: (0.0, -0.171, 0.13112, -0.10245, 0.0648, -0.036412, 0.016617, -0.0051973, 0.00090838, -6.3376e-05),
    8: (0.0, -0.09515, 0.049101, -0.038285, 0.018194, -0.0057016, 0.00097146, -6.5586e-05, 0.0, 0.0),
    9: (0.0413, 0.017033, -0.0017585, 0.00017441, 8.4306e-05, 1.4191e-05, -3.5855e-06, 0.0, 0.0, 0.0),
    10: (-1.1886, 0.021305, 0.00068609, -6.8622e-05, -1.2713e-05, 8.442e-07, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -0.0037668, 0.0020784, -0.00077393, 9.2536e-05, -4.7795e-06, 8.7964e-08, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.45, None),  # 1
    (2.6094, 0.6556, 1.85),
    (4.107, 0.5188, None),
    (6.5524, 0.5027, 1.53),
    (9.0771, 0.4436, None),  # 5
    (4.6886, 0.425, 1.53),
    (3.4691, 0.2965, None),
    (3.489, 0.7452, 1.53),
    (-2.6224, 0.6487, None),
    (-1.6348, 0.484, 1.53),  # 10
    (43.1532, 0.05, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5199, None),  # 13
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
