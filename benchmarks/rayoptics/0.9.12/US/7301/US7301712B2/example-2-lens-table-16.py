"""Miniature camera lens, 3 elements, 3.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (2.0583, -0.1983, 0.18892, -0.99116, 0.79724),
    3: (-3.0167, -0.18704, -0.030791, 0.084573, -0.09181),
    4: (0.0, -0.022863, 0.053472, 0.0021013, -0.011119),
    5: (-5.5091, -0.0056563, 0.033297, -0.0068881, -0.001794),
    6: (0.0, -0.04485, 0.025395, -0.0074272, 0.00067279),
    7: (-21.8659, -0.032435, 0.013768, -0.0024795, -8.244e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (-11.2515, 1.0585, 1.52542),
    (-0.7488, 0.1029, None),
    (-10.6642, 0.6, 1.58423),
    (0.8605, 0.6195, None),  # 5
    (4.8797, 1.1406, 1.6516),
    (-3.7876, 0.5, None),
    (0.0, 1.0, 1.51633),
    (0.0, 0.469, None),  # 9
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
