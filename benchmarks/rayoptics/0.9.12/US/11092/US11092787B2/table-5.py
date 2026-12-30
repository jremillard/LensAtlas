"""Miniature camera lens, 8 elements, 0.97 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.049  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.634411, -0.0257754, -0.000777871, 0.000175457, -9.26417e-06),
    6: (-0.924619, -0.0269641, -0.0213976, 0.00426637, -0.000238733),
    9: (-0.775575, -0.0310551, -0.0870697, 0.167071, -0.462873),
    10: (0.467503, -0.0229528, 0.00809821, -0.0421672, 0.0212893),
    11: (-0.692448, -0.00716165, 0.0601662, -0.286401, 0.238064),
    12: (-44.532811, 0.0241567, 0.0499825, -0.0288871, 0.00257081),
    13: (-6.659309, -0.0148317, 0.017324, 0.00502579, -0.00602897),
    14: (-4.701856, -0.0792013, 0.0251214, 0.00273354, -0.00291183),
    15: (-5.872608, -0.028168, -0.00249801, -0.00279954, -0.00150945),
    16: (6.74014, 0.00487719, -0.0119432, -0.00270418, 0.000695682),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.0, 2.25, 1.516798),  # 1
    (15.0, 2.25, None),
    (13.998, 0.7, 1.72916),
    (2.7, 1.229441, None),
    (2.17522, 1.0, 1.5441),  # 5
    (0.78702, 2.050149, None),
    (3.254, 1.314802, 1.834805),
    (-11.688, 0.979771, None),
    (2.19808, 0.990153, 1.5441),
    (-1.28587, 0.05, None),  # 10
    (-1.33455, 0.4, 1.651),
    (3.2987, 0.05, None),
    (1.65488, 0.559187, 1.5441),
    (2.51666, 0.069343, None),
    (1.48798, 0.56267, 1.5441),  # 15
    (6.81283, 0.534485, None),
    (0.0, 0.11, 1.516798),
    (0.0, 0.346522, None),  # 18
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
