"""Zoom lens, 13 elements, 30.9169 to 147.7946 mm, f/4.02 to 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d13, d18, d24
    1: (0.8482, 5.4134, 2.4631, 17.6574, 7.1756),
    2: (10.3647, 3.6051, 4.2714, 9.7281, 26.377),
    3: (25.4903, 1.8177, 6.0588, 1.8177, 68.0529),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.9548, -6.18887e-05, -1.54322e-07, -2.57961e-09, 1.43098e-11),
}  # fmt: skip


def rows(d3, d10, d13, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (51.0994, 5.0894, 1.48749),  # 1
        (-44.119, 1.3329, 1.84666),
        (-76.0097, d3, None),
        (27.3639, 0.9694, 1.6968),
        (10.437, 3.6353, None),  # 5
        (-68.4246, 0.9694, 1.835),
        (38.4023, 0.3635, None),
        (14.8954, 3.8776, 1.71736),
        (-26.0186, 0.9694, 1.835),
        (65.3204, d10, None),  # 10
        (-9337.4469, 2.06, 1.5168),
        (-19.2331, 2.1812, None),
        (0.0, d13, None),
        (-17.1666, 3.0294, 1.48749),
        (-8.001, 0.9694, 1.84666),  # 15
        (-12.7488, 0.1212, None),
        (80.0472, 2.4235, 1.48749),
        (-21.8595, d18, None),
        (-197.0321, 2.9803, 1.84666),
        (-28.2805, 1.7494, None),  # 20
        (-42.5548, 1.2118, 1.835),
        (340.6548, 4.3603, None),
        (-16.2846, 1.4541, 1.8042),
        (-297.6284, d24, None),  # 24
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
