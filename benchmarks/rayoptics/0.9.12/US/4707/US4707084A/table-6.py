"""Projection lens for a television tube, 77.744 mm, F/1.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.01, 4.8e-07, -1.63e-10, 1.39e-13, -2.07e-17),
    3: (-1.0, 8.94e-08, 7.05e-12, 8.57e-15, -3.18e-17),
    4: (0.01, 3.14e-07, 8.71e-11, -1.36e-13, 0.0),
    6: (0.0, 1.59e-07, 2.77e-10, -7.11e-14, -9.9e-18),
    7: (-1.0, -6.87e-06, 3.95e-09, -4.06e-12, 6.38e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (864.113, 6.243, 1.491),  # 1
    (172.923, 37.868, None),
    (56.297, 26.966, 1.491),
    (-400.05, 11.382, None),
    (187.805, 16.248, 1.491),  # 5
    (-107.571, 45.408, None),
    (-42.673, 2.0, 1.491),
    (0.0, 7.099335, None),  # 8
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
