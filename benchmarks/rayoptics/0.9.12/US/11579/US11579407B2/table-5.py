"""Telephoto lens, 3 elements, 27.5 mm, f/3.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (99.0, 0.0014997, 0.0015998, -0.00037653, 3.8689e-05, -1.217e-06, -1.3425e-07, 1.5738e-08, -6.3833e-10, 9.5334e-12),
    2: (99.0, 0.00051692, 0.0025014, -0.00059174, 6.659e-05, -3.0652e-06, -1.0706e-07, 1.9882e-08, -8.9467e-10, 1.4168e-11),
    4: (-3.554, 0.0004182, 0.00077404, -0.00022635, 3.5778e-05, -3.4967e-06, 2.1543e-07, -8.1367e-09, 1.7186e-10, -1.554e-12),
    5: (-1.0613, -0.0031286, 0.00054574, -0.00014096, 2.5731e-05, -3.0101e-06, 2.2157e-07, -9.8565e-09, 2.3949e-10, -2.4061e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-400.0, 0.3, 1.546),  # 1
    (-1497.2681, 0.6962, None),
    (0.0, 0.025, None),
    (4.6683, 1.6791, 1.666),
    (3.2023, 1.3181, None),  # 5
    (12.2072, 1.1815, 1.642),
    (-22.7174, 5.6239, None),
    (0.0, 0.21, 1.517),
    (0.0, 18.915907, None),  # 9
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
