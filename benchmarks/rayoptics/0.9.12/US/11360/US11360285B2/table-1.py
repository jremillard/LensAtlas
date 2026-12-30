"""Miniature camera lens, 6 elements, 1.137 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.057  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.007776, -0.00031, -1.7e-05, 0.0),
    4: (0.0, 0.008257, 0.000568, 0.000965, 0.0),
    5: (0.0, -0.01791, -0.0007, 0.0, 0.0),
    6: (0.0, 0.004021, 0.000687, 0.0, 0.0),
    10: (0.0, 0.02334, -0.02677, 0.005554, 0.0004),
    11: (0.0, -0.0048, -0.00216, 5.1e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.57, 0.75, 1.7725),  # 1
    (2.781, 1.554, None),
    (16.822, 0.417, 1.5348),
    (1.758, 1.376, None),
    (-6.329, 2.2, 1.6142),  # 5
    (-2.604, 0.816, None),
    (0.0, 0.515, None),
    (5.806, 1.126, 1.6201),
    (-2.826, 0.194, None),
    (-3.637, 0.4, 1.6612),  # 10
    (3.229, 0.11, None),
    (2.702, 1.439, 1.5441),
    (-2.707, 0.1, None),
    (0.0, 0.4, 1.5168),
    (0.0, 2.109, None),  # 15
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
