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
    1: (-2.994, -4.383e-08, 2.335e-10, -3.533e-13, 1.202e-16),
    3: (-5.649, -4.14e-07, 9.64e-11, 3.347e-13, -1.385e-16),
    6: (-0.909, 1.329e-07, -9.518e-11, 3.095e-14, -4.77e-18),
    7: (-0.285, -2.098e-07, 1.719e-11, 4.429e-15, -1.408e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (120.118, 15.7, 2.403),  # 1
    (0.0, 14.6, None),
    (-58.739, 4.1, 2.403),
    (194.437, 11.1, None),
    (0.0, 13.6, 2.403),  # 5
    (-91.244, 2.1, None),
    (190.869, 9.3, 2.403),
    (0.0, 91.771, None),  # 8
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
