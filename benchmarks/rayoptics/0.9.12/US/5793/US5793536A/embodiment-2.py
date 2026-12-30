"""Zoom lens, 10 elements, 1 to 2.82532 mm, f/3.6 to 5.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d18, d19
    1: (1.57736, 0.0, 1.57698),
    2: (0.64659, 0.24272, 1.98962),
    3: (0.11582, 0.48545, 2.80274),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.85, 0.14522, 0.30159, -0.53659, 0.35744),
}  # fmt: skip


def rows(d7, d18, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (2.6812, 0.0825, 1.840421),  # 1
        (0.7476, 0.0015, 1.50803),
        (0.6291, 0.4223, None),
        (-7.9732, 0.0777, 1.6935),
        (2.8752, 0.0049, None),  # 5
        (1.4401, 0.1942, 1.79504),
        (24.2724, d7, None),
        (0.0, 0.0243, None),
        (1.1005, 0.1505, 1.603001),
        (15.5934, 0.0049, None),  # 10
        (1.1748, 0.1311, 1.603001),
        (3.5567, 0.0049, None),
        (0.82, 0.2185, 1.5168),
        (-2.0555, 0.1117, 1.834),
        (0.6163, 0.0728, None),  # 15
        (1.9344, 0.0485, 1.772789),
        (0.6819, 0.2476, 1.51823),
        (-1.4145, d18, None),
        (0.0, d19, None),  # 19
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
