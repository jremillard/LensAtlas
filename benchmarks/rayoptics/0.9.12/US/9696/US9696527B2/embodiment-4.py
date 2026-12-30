"""Projection lens, 6 elements, 11.4 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.57  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (18.122, 0.00072607, -1.2056e-05, 2.2546e-07, -2.2741e-09, 1.1716e-11),
    2: (1.4954, 0.00098909, -1.9474e-05, 1.0574e-06, 0.0, 0.0),
    3: (-0.90214, 7.2608e-05, -7.1677e-06, 5.5097e-07, 2.9984e-08, -4.2958e-10),
    4: (-1.5426, 0.00038482, -6.9597e-06, 2.0688e-06, 0.0, 0.0),
    9: (-2.3314, -4.6089e-05, -1.0805e-06, 1.1622e-08, 1.8146e-10, -1.0699e-11),
    10: (0.48535, 0.00013026, 1.5653e-06, -4.0172e-10, 3.1842e-10, -3.2575e-12),
    11: (-1.6177, -8.9472e-06, 3.662e-07, -3.8505e-09, -2.1644e-10, 3.0645e-13),
    12: (440.5, -3.093e-05, -5.7423e-07, -1.5939e-08, -2.2584e-11, 2.3708e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (38.604, 5.011, 1.53116),  # 1
    (13.013, 0.1, None),
    (4.911, 2.2, 1.84666),
    (4.863, 4.609, None),
    (0.0, 1.582, None),  # 5
    (-5.906, 1.2, 1.84666),
    (60.494, 3.34, 1.816),
    (-9.886, 0.1, None),
    (26.101, 5.0, 1.53116),
    (-10.154, 0.1, None),  # 10
    (15.805, 4.0, 1.53116),
    (203.937, 0.4, None),
    (0.0, 13.0, 1.7433),
    (0.0, 0.5, None),
    (0.0, 1.1, 1.5),  # 15
    (0.0, 0.3, None),  # 16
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
