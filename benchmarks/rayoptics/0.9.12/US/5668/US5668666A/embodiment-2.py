"""Zoom lens, 26 elements, 6.5 to 94 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.33  # no value depends on it

POSITIONS = {  # d8, d16, d19, d47
    1: (0.75, 47.84, 4.88, 1.914237),
    2: (34.49, 9.18, 9.9, 1.800861),
    3: (45.47, 3.7, 4.4, 1.80729),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 0.0, -7.4565e-12, 8.9183e-15),
    11: (0.0, 8.094e-06, -4.4929e-08, 4.6469e-10),
}  # fmt: skip


def rows(d8, d16, d19, d47):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (-453.573, 1.9, 1.84666),  # 1
        (169.447, 2.8, None),
        (174.47, 9.4, 1.43875),
        (-150.519, 6.9, None),
        (94.922, 8.7, 1.49782),  # 5
        (-441.788, 0.1, None),
        (58.543, 7.4, 1.7481),
        (197.358, d8, None),
        (60.562, 0.9, 1.90265),
        (11.692, 5.5, None),  # 10
        (-55.558, 0.9, 1.7481),
        (42.524, 0.1, None),
        (20.282, 6.2, 1.6175),
        (-17.643, 0.9, 1.80411),
        (41.633, 2.4, 1.86074),  # 15
        (5147.649, d16, None),
        (-24.915, 0.9, 1.7481),
        (54.347, 2.7, 1.86074),
        (-402.411, d19, None),
        (-68.073, 3.6, 1.4645),  # 20
        (-27.589, 0.1, None),
        (52.987, 5.4, 1.48749),
        (-88.727, 0.1, None),
        (65.278, 7.1, 1.50137),
        (-39.536, 1.2, 1.86994),  # 25
        (-171.805, 3.1, None),
        (-37.114, 2.0, 1.56883),
        (28.554, 4.5, 1.86074),
        (508.281, 4.4, None),
        (-49.297, 1.5, 1.59507),  # 30
        (29.06, 6.0, 1.49782),
        (-111.347, 6.3, None),
        (144.233, 5.0, 1.49782),
        (-46.915, 5.2, None),
        (45.758, 6.0, 1.4645),  # 35
        (-56.878, 0.7, None),
        (-71.071, 1.0, 1.86994),
        (32.743, 7.3, 1.48749),
        (-42.526, 0.1, None),
        (157.576, 5.4, 1.53172),  # 40
        (-29.546, 1.0, 1.86994),
        (-130.985, 0.1, None),
        (29.193, 4.4, 1.48749),
        (396.495, 10.0, None),
        (0.0, 30.0, 1.60342),  # 45
        (0.0, 16.2, 1.5168),
        (0.0, d47, None),  # 47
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
