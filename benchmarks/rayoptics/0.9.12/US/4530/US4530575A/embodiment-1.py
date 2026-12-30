"""Projection television lens, 100 mm F/1.3, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1740.488  # of the object

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 0.00019007, 8.8656e-09, -9.9556e-12, 6.2736e-15, 5.5916e-19, 2.7606e-21, 3.6815e-26, -1.3897e-30),
    5: (0.0, 0.0013636, 7.3412e-07, 4.0434e-10, -1.5449e-15, -4.3637e-19, -1.7676e-21, -6.8839e-26, -2.416e-30),
    8: (0.0, -0.02002, 9.325e-06, -4.8121e-09, -1.3343e-12, 1.9717e-15, 5.6207e-19, -9.461e-22, 2.3969e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (70.55, 19.7, 1.517),  # 1
    (1926.62, 0.9, None),
    (62.7, 19.6, 1.491),
    (-107.96, 2.9, 1.592),
    (66.41, 45.8, None),  # 5
    (84.99, 12.8, 1.589),
    (-171.71, 29.7, None),
    (0.0, 2.8, 1.491),
    (346.16, 3.1, None),
    (368.34, 4.2, 1.536),  # 10
    (304.7, 0.0, None),  # 11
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
                coefs=[*terms],  # starts with r^2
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
