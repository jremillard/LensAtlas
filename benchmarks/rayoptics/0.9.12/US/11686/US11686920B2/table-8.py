"""Miniature camera lens, 6 elements, 3.244 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-7.681703, 0.002013, -0.000288, 2.5e-05, 0.0),
    2: (0.061406, -0.000388, 0.000518, -0.000389, 0.0),
    3: (0.5422, 0.004976, 0.000134, 0.0, 0.0),
    4: (-0.211763, 0.002146, -0.000167, 0.0, 0.0),
    8: (-22.17865, 0.007454, -0.000645, 1.1e-05, 0.0),
    9: (-2.361881, 0.001728, -0.000264, 1.4e-05, 0.0),
    10: (3.825378, -0.00665, -0.000113, 0.000164, -1.1e-05),
    11: (-1.851574, -0.00174, -8.1e-05, 0.000118, -9e-06),
    12: (-1.778214, 0.00078, -0.000226, 1.2e-05, 0.0),
    13: (0.96103, -0.011395, 0.001474, -0.00014, 5e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.045, 0.4, 1.5348),  # 1
    (1.938, 1.725, None),
    (-3.044, 1.382, 1.6612),
    (-4.628, 0.179, None),
    (0.0, -0.079, None),  # 5
    (11.199, 1.121, 1.6968),
    (-6.137, 1.56, None),
    (8.442, 2.055, 1.5348),
    (-2.953, 0.1, None),
    (-9.796, 0.653, 1.6612),  # 10
    (4.95, 0.1, None),
    (4.897, 1.568, 1.5348),
    (34.953, 0.5, None),
    (0.0, 0.4, 1.5168),
    (0.0, 1.786, None),  # 15
    (0.0, 0.4, 1.5168),
    (0.0, 0.15, None),  # 17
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
