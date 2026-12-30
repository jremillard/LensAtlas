"""Miniature camera lens, 6 elements, 4.25 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.0, -0.017, 0.022, -0.02, 0.0),
    2: (0.0, -0.051, 0.129, -0.153, 0.049, 0.0),
    3: (0.0, -0.15, 0.324, -0.337, 0.137, -0.008),
    4: (0.0, -0.185, 0.292, -0.251, 0.087, 0.0),
    5: (0.0, -0.152, 0.038, -0.016, 0.001, 0.0),
    6: (0.0, -0.115, 0.023, -0.013, 0.006, 0.0),
    7: (0.0, -0.032, 0.012, 0.003, -0.001, 0.0),
    8: (0.0, -0.014, 0.015, -0.001, -0.002, 0.0),
    9: (-4.67, -0.042, 0.054, -0.034, 0.011, -0.002),
    10: (-3.188, -0.081, 0.062, -0.033, 0.012, -0.002),
    11: (0.0, -0.071, 0.004, 0.003, -0.001, 0.0),
    12: (-6.364, -0.044, 0.009, -0.002, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.032, 0.593, 1.547),  # 1
    (-55.8755, 0.109, None),
    (3.7856, 0.3, 1.639),
    (1.7117, 0.286, None),
    (3.8935, 0.354, 1.639),  # 5
    (3.3238, 0.1, None),
    (13.9523, 0.576, 1.547),
    (-5.0612, 0.349, None),
    (-1.7112, 0.632, 1.547),
    (-0.9824, 0.1, None),  # 10
    (5.4508, 0.739, 1.547),
    (1.1514, 0.323, None),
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
