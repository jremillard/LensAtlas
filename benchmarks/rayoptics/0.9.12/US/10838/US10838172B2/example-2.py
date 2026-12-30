"""Miniature camera lens, 4 elements, 5.415 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.00595, 0.0126, 0.00866, -0.0183, 0.0359, 0.0, 0.0),
    2: (22.8, 0.0741, 0.0303, 0.0149, -0.119, 0.0, 0.0, 0.0),
    3: (0.0, 0.167, 0.0237, -0.136, 0.0413, -0.00936, 0.0112, 0.0),
    4: (9.92, 0.173, 0.0917, -0.21, 0.0917, 0.704, 0.0, 0.0),
    5: (14.8, -0.0665, -0.0295, 0.0132, -0.0013, -0.000747, -0.00488, 0.0),
    6: (3.45, -0.0539, 0.00472, -0.00125, -6.6e-05, 7.36e-05, -1.21e-05, 0.0),
    7: (-6960.0, -0.0738, 0.0625, -0.0285, 0.00753, -0.00115, 9.53e-05, -3.34e-06),
    8: (-4.61e+28, -0.132, 0.0795, -0.024, 0.0039, -0.000325, 1.07e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.239, 0.612, 1.547),  # 1
    (7.613, 0.03, None),
    (163.03, 0.236, 1.658),
    (3.488, 1.585, None),
    (-5.127, 1.265, 1.547),  # 5
    (4.907, 0.125, None),
    (28.221, 0.71, 1.642),
    (-49.849, 0.03, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.48, None),  # 10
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
