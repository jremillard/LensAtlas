"""Projection lens for flat display panels, wide angle. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.34  # no value depends on it
DISTANCE = 598.901  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 1.473936e-06, 1.384807e-09, 7.998037e-13, -2.162996e-16, -2.297162e-19, 4.067107e-22),
    2: (-1.0, 1.577617e-06, 2.081115e-09, 1.79232e-13, 1.283889e-14, 1.843717e-17, -4.317552e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (64.9391, 5.0, 1.491738),  # 1
    (22.8728, 26.17379, None),
    (30382.74, 2.5, 1.833995),
    (16.7146, 29.75796, None),
    (0.0, 25.0, None),  # 5
    (40.435, 3.5, 1.84666),
    (-2552.324, 1.0, None),
    (0.0, 1.86601, None),
    (0.0, 11.86539, None),
    (0.0, 5.2, None),  # 10
    (263.2549, 5.0, 1.48749),
    (-18.7263, 1.2, 1.833995),
    (42.7349, 0.7, None),
    (28.576, 6.5, 1.496998),
    (-36.7839, 0.2, None),  # 15
    (55.3202, 1.2, 1.833995),
    (16.7641, 8.9, 1.496998),
    (-81.5454, 0.2, None),
    (24.7515, 7.0, 1.496998),
    (-106.6722, 6.0, None),  # 20
    (0.0, 23.0, 1.5168),
    (0.0, 5.5, None),
    (0.0, 3.0, 1.5094),
    (0.0, 0.48246, None),  # 24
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
