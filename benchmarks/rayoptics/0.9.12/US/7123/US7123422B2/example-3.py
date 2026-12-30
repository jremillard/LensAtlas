"""Zoom lens, 12 elements, 55 to 194 mm, f/3.72 to 5.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d22
    1: (1.5759, 21.50538, 38.50002),
    2: (33.55799, 1.66215, 63.15804),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    15: (0.0, -6.1491e-09, -9.4702e-12, 2.9961e-14, -3.002e-15, 1.1891e-17),
}  # fmt: skip


def rows(d3, d8, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (51.02481, 1.4, 1.75692),  # 1
        (31.48045, 7.51878, 1.5168),
        (-152.65341, d3, None),
        (-88.08894, 2.87459, 1.84666),
        (-24.67927, 1.2, 1.6968),  # 5
        (69.33417, 2.22689, None),
        (-33.7756, 1.2, 1.772789),
        (467.93979, d8, None),
        (49.62686, 4.30672, 1.518601),
        (-63.09478, 0.8, None),  # 10
        (0.0, 1.0, None),
        (70.71528, 5.82118, 1.603001),
        (-23.46641, 1.2, 1.80384),
        (150.0, 0.0, 10001.0),
        (150.0, 0.1, None),  # 15
        (20.55443, 4.36333, 1.603001),
        (77.58508, 11.78884, None),
        (27.9154, 1.2, 1.804109),
        (11.5277, 5.28546, 1.60342),
        (-34.4836, 2.21402, None),  # 20
        (-16.26388, 2.0, 1.748099),
        (153.5842, d22, None),  # 22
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
                coefs=[*terms],  # starts with r^2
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
print(json.dumps(out))
