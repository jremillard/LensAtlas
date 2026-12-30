"""Zoom lens, 21 elements, 8.75 to 127 mm, f/1.72 to 2.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.44  # no value depends on it

POSITIONS = {  # d8, d16, d19, d39
    1: (0.8543, 47.8103, 5.026, 2.020612),
    2: (34.4666, 9.2889, 9.9351, 2.023225),
    3: (45.6605, 3.7487, 4.2814, 2.018348),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 1.6949e-07, -7.4565e-12, 8.9183e-15),
    11: (0.0, 8.0949e-06, -4.4929e-08, 4.6469e-10),
}  # fmt: skip


def rows(d8, d16, d19, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (-453.573, 1.9, 1.84666),  # 1
        (169.447, 2.82, None),
        (174.47, 9.4, 1.43875),
        (-150.519, 6.94, None),
        (94.922, 8.7, 1.49782),  # 5
        (-441.788, 0.1, None),
        (58.543, 7.4, 1.7481),
        (195.841, d8, None),
        (60.562, 0.9, 1.90265),
        (11.692, 5.5, None),  # 10
        (-55.558, 0.9, 1.7481),
        (42.524, 0.1, None),
        (20.282, 6.2, 1.6175),
        (-17.643, 0.9, 1.80411),
        (41.633, 2.4, 1.86074),  # 15
        (6504.092, d16, None),
        (-24.915, 0.9, 1.7481),
        (54.346, 2.7, 1.86074),
        (-400.129, d19, None),
        (-68.073, 3.6, 1.4645),  # 20
        (-27.589, 0.1, None),
        (52.986, 5.4, 1.48749),
        (-88.727, 0.1, None),
        (65.278, 7.1, 1.50137),
        (-39.536, 1.2, 1.86994),  # 25
        (-175.382, 36.3, None),
        (45.758, 6.0, 1.4645),
        (-56.878, 0.7, None),
        (-71.071, 1.0, 1.86994),
        (32.743, 7.3, 1.48749),  # 30
        (-42.526, 0.1, None),
        (157.576, 5.4, 1.53172),
        (-29.546, 1.0, 1.86994),
        (-130.985, 0.1, None),
        (29.193, 4.4, 1.48749),  # 35
        (396.494, 10.0, None),
        (0.0, 30.0, 1.60342),
        (0.0, 16.2, 1.5168),
        (0.0, d39, None),  # 39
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
