"""Infrared f-theta lens for drilling circuit boards, 100 mm, f/4, 10.6 µm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.134e-07, 4.6e-11, 4.115e-14, 1.009e-18),
    4: (2.496, 2.3e-07, -2.217e-11, -1.919e-14, -7.905e-18),
    6: (-2.149, 2.136e-08, 3.543e-13, -8.137e-17, 6.073e-20),
    7: (0.0, 2.204e-08, 1.48e-12, -3.712e-16, 1.285e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (402.071, 5.9, 2.403),  # 1
    (-942.046, 8.7, None),
    (-104.444, 9.2, 2.403),
    (-170.218, 53.8, None),
    (2113.454, 15.8, 4.003),  # 5
    (-229.588, 1.0, None),
    (-499.455, 4.3, 2.403),
    (855.181, 92.083, None),  # 8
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
