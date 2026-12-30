"""Miniature camera lens, 3 elements, 3.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (16.6569, -0.21175, 0.24986, -1.0799, 0.67759),
    3: (-3.0582, -0.20333, -0.010575, 0.036568, -0.07242),
    4: (0.0, 0.021456, -0.041265, 0.033083, -0.0035946),
    5: (-5.0261, 0.014181, 0.018308, -0.021621, 0.0074684),
    6: (0.0, -0.073992, 0.050526, -0.010842, -0.0005795),
    7: (-6.1449, -0.012884, -0.017773, 0.015345, -0.0031206),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (-6.5436, 1.0517, 1.52542),
    (-0.7168, 0.1, None),
    (-30.012, 0.6, 1.58423),
    (0.7919, 0.5843, None),  # 5
    (3.999, 1.2677, 1.52542),
    (-2.9858, 0.5, None),
    (0.0, 1.0, 1.51633),
    (0.0, 0.3868, None),  # 9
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
