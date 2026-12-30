"""Projection lens, 13 elements, focal length 1, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    1: (0.0, 1.9977e-07, 0.010935, -0.0024634, -0.00027147, 0.0001713, -1.3388e-05, -1.9929e-06, 2.3634e-07, 6.6699e-09),
    2: (-1.1079, 0.0033301, 0.0078639, -0.0020224, 1.5458e-05, 2.1341e-05, -3.5084e-06, 1.8556e-06, -1.9641e-07, -8.9998e-09),
    16: (0.0, 0.0, 0.014662, 0.0, 0.00021671, 0.0, 0.00019053, 0.0, 9.5129e-05, 0.0),
    17: (0.0, 0.0, 0.015981, 0.0, -6.0264e-05, 0.0, 6.5092e-05, 0.0, 6.6905e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.6869, 1.491),  # 1
    (10.3637, 1.9606, None),
    (9.1302, 0.2997, 1.80517),
    (3.1861, 2.196, None),
    (-14.5376, 0.2497, 1.804),  # 5
    (2.6853, 1.5198, 1.6398),
    (-2.4484, 0.2497, 1.804),
    (89.952, 5.9937, None),
    (0.0, 1.0614, None),
    (0.0, 1.4162, None),  # 10
    (3.2518, 0.4864, 1.84665),
    (14.327, 1.0, None),
    (-6.5955, 0.1623, 1.804),
    (2.5515, 1.0306, 1.497),
    (-3.2642, 0.025, None),  # 15
    (-4.8716, 0.3744, 1.491),
    (-12.1605, 0.1217, None),
    (7.1632, 1.1537, 1.497),
    (-1.982, 0.1686, 1.834),
    (4.3375, 0.9838, 1.51633),  # 20
    (-4.6111, 0.0625, None),
    (10.1796, 1.1474, 1.497),
    (-3.4273, 3.2803, None),
    (0.0, 1.4984, 1.835),
    (0.0, 3.5338, 1.5168),  # 25
    (0.0, 0.001243218, None),  # 26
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
