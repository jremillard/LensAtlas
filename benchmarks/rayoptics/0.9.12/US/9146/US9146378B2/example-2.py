"""Miniature camera lens, 3 elements, 1.1 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.055  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-90.0, -1.288, -2.333, -35.006, 0.0, 0.0, 0.0),
    2: (1.2854, -1.7043, 4.4927, -8.5048, 0.0, 0.0, 0.0),
    4: (-2.2784, -6.3308, -2.5192, -357.17, 17561.0, -94560.0, 0.0),
    5: (-3.5621, -11.946, 108.24, -1161.6, 9002.1, -22990.0, 0.0),
    6: (-1.6507, -4.2389, 19.34, -54.668, 89.851, -81.882, 30.924),
    7: (-6.6831, -1.4062, 3.7828, -5.4794, 1.515, 3.4034, -2.8318),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.85, 0.273, 1.535),  # 1
    (-0.95, -0.014, None),
    (0.0, 0.317, None),
    (-0.269, 0.194, 1.53),
    (-0.28, 0.025, None),  # 5
    (0.583, 0.227, 1.543),
    (0.453, 0.2, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.317, None),  # 9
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
