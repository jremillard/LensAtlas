"""Zoom lens, 16 elements, 33.61 to 64.071 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d7, d10, d21, d23
    1: (4.889, 17.077, 26.204, 3.282, 15.499),
    2: (22.111, 9.097, 14.47, 5.852, 15.422),
    3: (34.59, 2.873, 1.961, 8.456, 19.071),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -2.2417e-06, -5.0207e-09, -1.318e-11, -1.1676e-14),
    12: (0.0, 2.4469e-06, -3.4189e-09, -1.764e-11, 0.0),
    22: (0.0, -4.7516e-06, 7.5805e-09, -3.3917e-11, 5.2583e-14),
    23: (0.0, -5.9451e-06, 5.7516e-10, -4.1954e-11, 8.3172e-15),
}  # fmt: skip


def rows(d2, d7, d10, d21, d23):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (107.991, 8.619, 1.62041),  # 1
        (-1158.126, d2, None),
        (889.021, 2.101, 1.834),
        (36.824, 7.223, None),
        (-131.793, 1.851, 1.70154),  # 5
        (38.515, 5.237, 2.001),
        (129.524, d7, None),
        (96.125, 1.851, 1.48749),
        (43.805, 4.794, 1.84666),
        (161.329, d10, None),  # 10
        (91.643, 4.894, 1.58313),
        (-353.919, 3.757, None),
        (0.0, 6.423, None),
        (-52.187, 1.969, 1.72825),
        (119.326, 8.84, 1.497),  # 15
        (-56.373, 0.197, None),
        (136.023, 9.582, 1.59282),
        (-57.624, 0.197, None),
        (47.308, 2.101, 1.834),
        (25.599, 13.117, 1.59282),  # 20
        (-275.086, d21, None),
        (97.414, 1.707, 1.6935),
        (24.661, d23, None),
        (68.746, 6.339, 1.95375),
        (-62.637, 1.503, None),  # 25
        (-81.643, 1.589, 1.6727),
        (25.034, 5.318, 1.91082),
        (55.154, 23.665, None),  # 28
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
