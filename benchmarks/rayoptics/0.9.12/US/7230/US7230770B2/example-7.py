"""Projection lens for flat display panels, wide angle. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.35  # no value depends on it
DISTANCE = 713.26  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 9.159437e-07, -9.989874e-12, -9.009157e-15, -1.575391e-17, 8.230552e-21, 2.327705e-25),
    2: (-1.0, 3.524965e-06, 9.116012e-10, 2.791581e-12, -1.326122e-15, -1.566026e-18, -2.746372e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (126.1051, 6.5, 1.491738),  # 1
    (22.0758, 32.80226, None),
    (-69.51, 3.5, 1.58913),
    (33.489, 36.78476, None),
    (193.0, 8.5, 1.833995),  # 5
    (-87.238, 1.0, None),
    (0.0, 84.43506, None),
    (0.0, 9.4331, None),
    (59.649, 4.0, 1.496998),
    (-22.786, 1.2, 1.833995),  # 10
    (91.44, 1.5, None),
    (1084.66, 3.2, 1.62229),
    (-38.15, 12.33184, None),
    (110.085, 4.0, 1.496998),
    (-39.875, 0.2, None),  # 15
    (32.324, 3.5, 1.52249),
    (156.48, 3.2, None),
    (0.0, 3.0, 1.52249),
    (0.0, 2.0, None),
    (0.0, 25.0, 1.60738),  # 20
    (0.0, 4.0, None),
    (0.0, 3.0, 1.5094),
    (0.0, 0.48071, None),  # 23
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
