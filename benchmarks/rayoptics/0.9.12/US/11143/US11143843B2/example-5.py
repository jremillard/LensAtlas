"""Dot projector lens, 2 lenses, 3.33 mm, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.147, -0.16234, 0.87888, -8.6559, 39.419, -107.05, 156.14, -98.248),
    2: (-0.0226, 0.94369, 4.5172, -25.322, 242.99, -171.73, 0.0, 0.0),
    3: (-44.3554, -2.8546, 26.308, -267.71, 1699.0, -5866.8, 7723.6, 0.0),
    4: (-0.2728, -0.005824, -0.090683, 0.67866, -3.0133, 7.0028, -8.3009, 3.8635),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.7176, 1.1292, 1.53),  # 1
    (0.7276, 0.4505, None),
    (-1.3104, 1.3695, 1.51),
    (-0.8798, 0.053, None),
    (0.0, 10000.0, None),  # 5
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
