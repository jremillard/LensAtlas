"""Miniature camera lens, 3 elements, 2.14 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.15615, -0.20028, 3.8179, -19.847, 35.493, -0.031247, 0.0, 0.0),
    3: (-18.101, -0.16072, -0.30701, 13.662, -135.31, 7.743e-07, 0.0, 0.0),
    4: (-22.14, -0.34201, -0.28057, -5.49, 217.6, -1534.4, 0.0, 0.0),
    5: (-1.0, 0.20123, 2.7838, 2.1356, 2.3746, 12.727, 0.0, 0.0),
    6: (-1.0, -0.94437, 0.46796, 1.1922, -6.0782, -52.099, 108.57, 183.59),
    7: (-3.0247, -0.22536, 0.081289, -0.17465, 0.10234, -0.0053963, -0.043192, 0.018571),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.117, None),  # 1
    (0.676, 0.368, 1.544),
    (5.411, 0.122, None),
    (-2.217, 0.22, 1.64),
    (96.805, 0.238, None),  # 5
    (-30.371, 0.969, 1.544),
    (3.357, 0.2, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.162, None),  # 9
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
