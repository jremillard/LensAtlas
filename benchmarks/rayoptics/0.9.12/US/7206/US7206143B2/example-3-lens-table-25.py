"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.00033473, 0.0055328, 0.0011133, 0.0),
    4: (4.6682, -0.018046, 0.059706, -0.023485, 0.0088554),
    5: (-88.8288, 0.023469, -0.015225, 0.003898, 0.0),
    6: (192.4597, 0.058402, -0.028706, 0.0068722, 0.0),
    7: (-0.8885, 0.021238, -0.0039995, 0.0028581, 0.00011619),
    8: (-2.9206, -0.021761, -0.0033999, 0.0012756, -7.8141e-05),
    9: (-2.3084, -0.039894, 0.0053319, -0.00068344, 5.1655e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (2.9914, 0.8699, 1.60311),
    (-9.5883, 0.3684, None),
    (-3.2245, 0.6, 1.57268),
    (5.3819, 0.2148, None),  # 5
    (-24.3563, 1.0248, 1.50913),
    (-2.4488, 0.2, None),
    (1.8353, 0.852, 1.50913),
    (1.6319, 1.5351, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.4315, None),  # 11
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
