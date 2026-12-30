"""Zoom lens, 8 elements, 5.97 to 16.88 mm, f/2.68 to 4.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (20.111, 4.759, 3.457, 1.001546),
    2: (8.93, 10.445, 3.056, 1.001635),
    3: (2.078, 19.078, 3.054, 1.001303),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000350213, -8.45461e-06, 3.87166e-07, -2.37791e-08, 4.86388e-10, -3.79112e-13, -1.52048e-13, 1.32883e-15),
    8: (0.0, -9.80638e-05, -3.44779e-07, -4.47522e-08, -8.3743e-10, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 0.000183538, 6.09812e-07, 3.7236e-07, -1.70939e-08, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -4.21513e-05, 2.95947e-06, -1.235e-07, 2.32351e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (51.31, 1.2, 1.7433),  # 1
        (9.499, 1.12, None),
        (14.486, 1.2, 1.8061),
        (6.911, 3.47, None),
        (15.461, 2.06, 1.84666),  # 5
        (56.433, d6, None),
        (0.0, 1.0, None),
        (8.571, 1.81, 1.7433),
        (38.021, 2.22, None),
        (10.292, 1.0, 1.84666),  # 10
        (4.918, 1.83, 1.48749),
        (8.816, 0.57, None),
        (22.0, 1.61, 1.48749),
        (-33.647, d14, None),
        (13.767, 1.83, 1.5168),  # 15
        (39.344, d16, None),
        (0.0, 3.33, 1.5168),
        (0.0, d18, None),  # 18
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
