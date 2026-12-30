"""Miniature camera lens, 3 elements, 2.06 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.3997, -0.14933, 1.3064, -15.624, 17.483, -122.13, 0.0, 0.0),
    3: (-30.0, -1.0022, -6.4357, 36.118, -77.136, -186.95, 0.0, 0.0),
    4: (-26.581, -1.5624, 4.6415, -12.439, 235.49, -887.52, 0.0, 0.0),
    5: (-1.0, -0.43331, 4.0499, 6.1344, 70.603, -147.76, 0.0, 0.0),
    6: (-1.0, -1.3087, -2.4324, 16.875, -94.124, 180.86, -497.64, 613.5),
    7: (-0.39061, -0.44343, 0.11347, -0.11546, 0.010894, -0.035398, -0.016754, 0.019255),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.065, None),  # 1
    (0.713, 0.348, 1.544),
    (17.913, 0.094, None),
    (-2.701, 0.204, 1.65),
    (0.0, 0.302, None),  # 5
    (-26.455, 0.72, 1.544),
    (2.485, 0.2, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.249, None),  # 9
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
