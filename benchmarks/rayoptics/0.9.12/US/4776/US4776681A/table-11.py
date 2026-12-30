"""Projection lens for a television tube, 77.89 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.863e-06, -2.21e-10, 3.575e-13, -2.164e-16, 1.158e-19, -2.149e-23),
    2: (0.0, -1.562e-06, 3.054e-10, -1.572e-13, 1.507e-16, -3.256e-20, 3.603e-24),
    5: (-1.0, 9.945e-07, 8.919e-10, 2.028e-13, 5.708e-17, 1.91e-20, 1.193e-24),
    6: (-1.0, 1.66e-06, 1.445e-09, 7.721e-14, 7.461e-17, 1.131e-19, 5.59e-23),
    7: (0.01, -5.606e-06, 9.556e-09, -9.504e-12, 6.372e-15, -2.957e-18, 8.632e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (276.954, 8.0, 1.492),  # 1
    (-713.989, 39.544, None),
    (64.059, 21.0, 1.527),
    (-345.419, 8.542, None),
    (281.339, 9.0, 1.492),  # 5
    (-243.16, 41.801, None),
    (-38.694, 5.0, 1.586),
    (-46.0, 7.0, 1.46),
    (0.0, 0.0, None),  # 9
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
