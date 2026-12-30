"""Camera lens, 6 elements, 4.09 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.274, -0.009, 0.005, -0.006, -0.003, 0.041),
    2: (0.0, -0.066, 0.281, -0.512, 0.53, -0.243),
    3: (0.0, -0.155, 0.485, -0.794, 0.716, -0.297),
    4: (0.126, -0.113, 0.384, -0.517, 0.422, -0.13),
    5: (-6.264, -0.123, 0.105, -0.067, -0.041, 0.0),
    6: (-0.264, -0.123, 0.105, -0.067, -0.041, 0.0),
    7: (0.0, -0.155, 0.019, -0.149, 0.32, -0.205),
    8: (0.0, 0.012, 0.003, -0.09, 0.137, -0.05),
    9: (-3.056, 0.037, -0.033, -0.013, 0.047, -0.044),
    10: (-2.403, 0.02, -0.015, 0.014, -0.001, -0.006),
    11: (0.961, -0.205, 0.095, -0.025, 0.003, 0.0),
    12: (-5.499, -0.07, 0.026, -0.006, 0.001, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.526, 0.368, 1.546),  # 1
    (40.7516, 0.103, None),
    (3.304, 0.265, 1.639),
    (1.6417, 0.346, None),
    (60.4625, 0.396, 1.546),  # 5
    (28.6383, 0.28, None),
    (-11.4963, 0.452, 1.546),
    (-1.8821, 0.2, None),
    (-1.0947, 0.366, 1.641),
    (-1.4527, 0.389, None),  # 10
    (3.6227, 0.867, 1.546),
    (1.5733, 0.261, None),
    (0.0, 0.3, 1.519),
    (0.0, 0.397, None),  # 14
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
