"""Miniature camera lens, 5 elements, 1.8942 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.096  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -0.001243, -5.12e-05, -1.966e-05, 1.343e-05, -1.441e-06),
    4: (-164.364, 0.002514, -0.0005718, 0.0004702, -9.439e-05, 8.644e-06),
    8: (-0.288, -0.000548, -0.038, 0.055, -0.044, 0.013),
    10: (4.605, -0.045, 0.047, -0.013, -0.0005787, 0.000894),
    11: (-0.432, -0.046, 0.061, -0.055, 0.043, -0.015),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (23.51, 0.943, 1.72),  # 1
    (2.733, 1.635, None),
    (-273.841, 3.289, 1.66),
    (62.909, 2.156, None),
    (4.973, 3.277, 1.61),  # 5
    (-4.973, 0.231, None),
    (0.0, -0.131, None),
    (3.441, 1.602, 1.54),
    (-2.592, 0.09, None),
    (-5.675, 0.412, 1.64),  # 10
    (2.614, 1.2, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.54, None),
    (0.0, 0.4, 1.5),
    (0.0, 0.2, None),  # 15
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
