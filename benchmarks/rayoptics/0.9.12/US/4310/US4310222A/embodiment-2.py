"""Retrofocus wide-angle lens, 14 elements, 14.2 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.71  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 9.556e-06, 2.591e-09, -1.015e-11, 2.128e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (38.794, 3.1, 1.72),  # 1
    (24.997, 12.41, None),
    (58.28, 5.02, 1.6031),
    (46.009, 0.15, None),
    (33.022, 1.7, 1.6968),  # 5
    (17.647, 5.39, None),
    (32.787, 1.3, 1.7725),
    (17.218, 6.32, None),
    (266.96, 1.5, 1.6968),
    (13.984, 12.08, 1.60342),  # 10
    (-43.016, 2.2, None),
    (0.0, 1.8, 1.51633),
    (0.0, 0.8, None),
    (74.564, 7.84, 1.51118),
    (-14.201, 0.94, None),  # 15
    (-12.614, 0.9, 1.7725),
    (-26.958, 1.7, None),
    (129.909, 2.0, 1.64769),
    (12.278, 6.9, 1.69895),
    (50.377, 0.83, None),  # 20
    (-80.749, 0.8, 1.84666),
    (28.151, 4.4, 1.48749),
    (-15.466, 0.15, None),
    (493.467, 2.85, 1.7725),
    (-33.952, 36.3, None),  # 25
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
