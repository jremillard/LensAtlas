"""Miniature camera lens, 6 elements, 3.23 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-7.681703, 0.001478, -0.000152, 1.1e-05),
    2: (0.061406, -0.000781, 7.9e-05, -0.000256),
    3: (0.5422, 0.004871, 0.000294, 0.0),
    4: (-0.211763, 0.003197, -0.000192, 0.0),
    8: (-22.17865, 0.006723, -0.000393, -1.6e-05),
    9: (-2.361881, 0.000913, -0.000116, -4e-06),
    10: (3.825378, -0.003579, 0.000122, 4.9e-05),
    11: (-1.851574, -0.000421, 0.000531, -3.1e-05),
    12: (-1.778214, 0.000251, 6.2e-05, -9e-06),
    13: (0.96103, -0.007494, 0.00069, -3.3e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.604, 0.4, 1.5348),  # 1
    (1.878, 1.625, None),
    (-3.112, 1.562, 1.6612),
    (-4.327, 0.172, None),
    (0.0, -0.072, None),  # 5
    (12.201, 1.119, 1.6968),
    (-6.172, 1.342, None),
    (18.042, 1.746, 1.5348),
    (-2.939, 0.1, None),
    (-7.26, 0.593, 1.6612),  # 10
    (6.556, 0.1, None),
    (5.226, 1.649, 1.5348),
    (-38.415, 0.5, None),
    (0.0, 0.4, 1.5168),
    (0.0, 0.1, None),  # 15
    (0.0, 0.4, 1.5168),
    (0.0, 2.262, None),  # 17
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
