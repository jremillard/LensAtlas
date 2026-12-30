"""Miniature camera lens, 3 elements, 4.95 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-0.68903, 0.0161, 0.00147, 0.00191, -0.00101, 0.0, 0.0, 0.0, 0.0),
    2: (25.40905, -0.0107, -0.0274, 0.0124, -0.011, 0.0, 0.0, 0.0, 0.0),
    4: (-1.49646, -0.00521, -0.217, 0.384, -0.347, 0.123, 2.27e-09, 3.23e-10, 3.8e-11),
    5: (0.853229, -0.0435, 0.0461, -0.00749, 0.00309, 0.0, 0.0, 0.0, 0.0),
    6: (-36.386, -0.0226, 0.00611, -0.000614, 2.18e-05, 0.0, 0.0, 0.0, 0.0),
    7: (-149773.5, -0.017, -0.00086, 0.000279, -1.26e-05, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.89474, 0.963884, 1.58313),  # 1
    (5.83313, 0.273431, None),
    (0.0, 0.798057, None),
    (-1.17555, 0.74489, 1.82114),
    (-2.15009, 0.1, None),  # 5
    (3.38558, 1.517494, 1.6935),
    (325.838, 2.030844, None),
    (0.0, 0.3, 1.56883),
    (0.0, 0.0171753, None),  # 9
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
