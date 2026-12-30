"""Camera lens, 6 elements, 16.419 mm, f/2.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0004, -0.00013384, -2.6712e-06, -1.7541e-08, -9.6131e-10, 9.0607e-12),
    2: (0.0004, -0.00013375, -3.7233e-06, -7.0089e-08, 8.4213e-10, 7.9111e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.4956, 3.5, 1.59),  # 1
    (13.1776, 0.461, None),
    (22.1628, 1.6857, 1.65),
    (8.4036, 5.9242, None),
    (0.0, 0.0, None),  # 5
    (25.0004, 4.7891, 1.74),
    (-14.9738, 0.1, None),
    (9.2999, 3.3107, 1.5),
    (-18.7163, 3.2584, 1.67),
    (6.8644, 0.7613, None),  # 10
    (13.2091, 5.2316, 1.59),
    (22.0033, 0.5, None),
    (0.0, 0.55, 1.52),
    (0.0, 2.0, None),
    (0.0, 0.5, 1.52),  # 15
    (0.0, 1.0183, None),  # 16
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
# From surface 12, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[11:-1])
print(json.dumps(out))
