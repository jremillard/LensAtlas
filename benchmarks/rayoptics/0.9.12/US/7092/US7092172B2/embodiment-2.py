"""Miniature camera lens, 4 elements, 4.7 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.20971, 0.0023654, 0.0031037, 0.0),
    2: (4.878, 0.0032966, -0.015751, 0.0),
    4: (-1.4015, -0.036868, -0.0056464, -0.067915),
    5: (-2.4168, 0.037716, -0.012219, 0.0),
    6: (10.107, 0.030421, -0.0092829, 0.0),
    7: (-2.5874, -0.016234, 0.0029518, 0.0),
    8: (-3.5486e+19, 0.00046389, -1.55e-05, 0.0),
    9: (-593180000.0, -0.0049294, -0.0014313, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.78, 1.01, 1.6779),  # 1
    (3.57, 0.21, None),
    (0.0, 0.43, None),
    (-1.72, 0.5, 1.5839),
    (-2.24, 0.1, None),  # 5
    (-4.4, 0.78, 1.5091),
    (-2.87, 0.1, None),
    (300.0, 1.63, 1.5091),
    (-84.94, 1.38, None),  # 9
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
