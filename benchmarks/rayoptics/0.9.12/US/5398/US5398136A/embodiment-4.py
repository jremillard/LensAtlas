"""Photographic lens, 5 elements, 24.3 mm, f/4.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-5.8009, 0.00028402, 3.042e-05, -1.7113e-06, 3.4253e-08, 7.6699e-11),
    6: (-2.7925, 0.00092843, 3.4757e-05, -1.3415e-06, 2.1137e-08, 1.6438e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-14.775, 0.9, 1.67339),  # 1
    (67.471, 0.7, None),
    (7.611, 2.8, 1.8042),
    (-87.028, 0.8, None),
    (-17.544, 1.4, 1.84666),  # 5
    (-25.641, 1.8, None),
    (0.0, 1.8, None),
    (12.092, 1.4, 1.7725),
    (12.66, 3.5, None),
    (-5.714, 1.0, 1.65446),  # 10
    (-8.392, 10.716, None),  # 11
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
