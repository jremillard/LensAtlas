"""Miniature camera lens, 6 elements, 4.306 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.0, -0.019, 0.024, -0.021, 0.0),
    2: (0.0, -0.052, 0.144, -0.165, 0.053, 0.0),
    3: (0.0, -0.18, 0.353, -0.356, 0.148, -0.009),
    4: (0.0, -0.186, 0.281, -0.238, 0.086, 0.0),
    5: (0.0, -0.031, -0.007, -0.002, -0.004, 0.0),
    6: (0.0, -0.009, -0.006, -0.004, 0.0, 0.0),
    7: (0.0, -0.074, 0.033, 0.006, -0.006, 0.0),
    8: (0.0, -0.067, 0.043, -0.015, 0.001, 0.0),
    9: (-4.386, -0.047, 0.058, -0.034, 0.011, -0.002),
    10: (-3.416, -0.094, 0.069, -0.032, 0.011, -0.001),
    11: (0.0, -0.038, -0.001, -0.004, -0.001, 0.0),
    12: (-6.557, -0.042, 0.009, -0.002, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9483, 0.649, 1.547),  # 1
    (-11.5949, 0.105, None),
    (4.1658, 0.3, 1.639),
    (1.6978, 0.32, None),
    (107.8343, 0.3, 1.639),  # 5
    (48.3653, 0.1, None),
    (19.1725, 0.401, 1.547),
    (263.362, 0.399, None),
    (-2.5449, 0.72, 1.547),
    (-0.9846, 0.1, None),  # 10
    (7.9794, 0.682, 1.547),
    (1.1624, 0.326, None),
    (0.0, 0.3, 1.519),
    (0.0, 0.848, None),  # 14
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
