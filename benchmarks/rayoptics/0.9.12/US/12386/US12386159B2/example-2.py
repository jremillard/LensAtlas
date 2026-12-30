"""Zoom lens, 16 elements, 10.29984 to 19.31945 mm, f/4.6301 to 5.83553. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.51  # no value depends on it

POSITIONS = {  # d10, d16, d19, d21, d23, d28, d30
    1: (32.5917, 2.94702, 1.5, 3.20723, 11.4491, 19.02252, 0.107785),
    2: (18.1044, 2.78457, 1.54877, 1.0, 9.9506, 25.04425, 0.107779),
    3: (2.0, 4.11328, 2.3198, 1.5, 8.86383, 33.77196, 0.108118),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.8998, -9.02e-06, -1.45e-08, 8.99e-11, 4.58e-13),
    4: (-5.6078, -6.39e-06, 4.84e-08, 1.53e-10, -2.96e-13),
    25: (0.0, 4.61e-05, 2.921e-07, -3e-09, 2.17e-11),
}  # fmt: skip


def rows(d10, d16, d19, d21, d23, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (66.922, 2.4, 1.7725),  # 1
        (17.7951, 0.2, 1.56093),
        (13.0065, 10.96, None),
        (44.9602, 0.2, 1.55389),
        (46.0476, 1.5, 1.7725),  # 5
        (20.8512, 5.49, None),
        (120.0, 1.3, 1.7725),
        (36.1878, 5.92, None),
        (37.0286, 3.92, 1.71736),
        (-749.889, d10, None),  # 10
        (51.0535, 2.05, 1.72825),
        (-32.8904, 0.8, 1.91082),
        (40.7464, 1.22, None),
        (22.0824, 2.28, 1.5168),
        (-35.2067, 1.63, None),  # 15
        (0.0, d16, None),
        (28.7991, 2.69, 1.53172),
        (-15.1315, 0.9, 1.90366),
        (-34.7347, d19, None),
        (-79.1048, 0.8, 1.91082),  # 20
        (55.1803, d21, None),
        (18.6322, 1.56, 1.5168),
        (31.533, d23, None),
        (-60.0021, 1.43, 1.5311),
        (-33.4796, 0.5, None),  # 25
        (49.3873, 0.8, 1.91082),
        (15.8208, 5.23, 1.48749),
        (-53.1349, d28, None),
        (0.0, 2.0, 1.5168),
        (0.0, d30, None),  # 30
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
