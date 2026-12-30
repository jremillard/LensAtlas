"""Miniature camera lens, 4 elements, 2.84 mm, f/1.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.2427, -0.0086268, 0.18135, -0.41026, 0.65354, -0.6596, 0.35488, -0.079136),
    2: (-10.3853, -0.20621, 0.44886, -0.74496, 0.64797, -0.29165, 0.055565, -0.0010031),
    3: (-2.7687, -0.31357, 1.0089, -2.5547, 2.9801, -1.8227, 0.6116, -0.091488),
    4: (-3.152, 0.28119, -0.61026, 0.61193, -0.80047, 1.0123, -0.6644, 0.16767),
    5: (-99.0, -0.47619, 1.7026, -3.9065, 5.2315, -4.1411, 1.7975, -0.33525),
    6: (-42.0643, -0.94663, 2.3214, -4.3221, 5.0489, -3.4822, 1.2961, -0.19721),
    7: (-5.8222, 0.016782, -0.13917, 0.043572, 0.03232, -0.023334, 0.0053079, -0.00041906),
    8: (-24.2922, 0.29019, -0.50161, 0.38861, -0.18595, 0.054264, -0.008684, 0.00057636),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6963, 0.4311, 1.62),  # 1
    (1.1858, 0.0817, None),
    (0.7807, 0.4055, 1.53),
    (1.3441, 0.6136, None),
    (16.3851, 0.3633, 1.53),  # 5
    (1.4746, 0.1863, None),
    (0.7459, 0.8842, 1.53),
    (2.2689, 0.2695, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5548, None),  # 10
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
print(json.dumps(out))
