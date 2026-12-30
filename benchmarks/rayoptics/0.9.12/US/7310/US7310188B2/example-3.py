"""Projection lens with plastic aspheres, 53 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.10671, -0.034241, -0.074917, 0.080334),
    4: (0.0, 0.0023882, -0.13119, -0.16157, 0.025907),
    11: (-0.0008, 0.16541, 0.11115, 0.21478, -0.037395),
    12: (0.0065, 0.17754, 0.18319, 0.020472, 0.45283),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-29.5273, 0.0691, 1.49601),  # 1
    (1.2465, 0.1322, None),
    (2.2861, 0.1234, 1.51007),
    (0.965, 1.0892, None),
    (2.7715, 0.2634, 1.8),  # 5
    (-3.6643, 0.5427, None),
    (0.0, 1.4664, None),
    (-0.9148, 0.0449, 1.7496),
    (3.4055, 0.2473, 1.76264),
    (-1.2415, 0.2913, None),  # 10
    (4.6813, 0.3386, 1.51007),
    (-3.5887, 0.0099, None),
    (1.8875, 0.3786, 1.63001),
    (-18.925, 0.5797, None),
    (0.0, 1.2087, 1.51633),  # 15
    (0.0, 0.0, None),  # 16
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
out["image"] = focus(lens)
print(json.dumps(out))
