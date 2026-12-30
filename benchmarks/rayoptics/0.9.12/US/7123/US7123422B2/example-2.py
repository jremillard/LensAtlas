"""Zoom lens, 13 elements, 56.91 to 194 mm, f/3.73 to 5.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d24
    1: (1.47621, 20.99175, 38.50002),
    2: (33.3356, 0.71119, 60.00421),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -9.4702e-12, 2.9961e-14, -3.002e-15, 1.1891e-17),
}  # fmt: skip


def rows(d5, d10, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (53.74734, 1.4, 1.75692),  # 1
        (32.60723, 7.51878, 1.5168),
        (-151.34076, 0.1, None),
        (84.5, 2.0, 1.5168),
        (88.0, d5, None),  # 5
        (-88.81223, 2.87459, 1.84666),
        (-25.54935, 1.2, 1.6968),
        (60.2004, 2.22689, None),
        (-33.85493, 1.2, 1.748099),
        (3205.27995, d10, None),  # 10
        (49.62686, 4.30672, 1.518601),
        (-74.99845, 0.8, None),
        (0.0, 1.0, None),
        (65.01156, 5.82118, 1.603001),
        (-23.76273, 1.2, 1.80384),  # 15
        (149.99989, 0.0, 10001.0),
        (150.00016, 0.1, None),
        (20.58525, 4.55222, 1.603001),
        (81.42333, 12.09084, None),
        (27.75124, 0.90446, 1.804109),  # 20
        (11.81096, 5.58386, 1.60342),
        (-37.34213, 2.32884, None),
        (-15.85966, 1.22709, 1.748099),
        (235.22793, d24, None),  # 24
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
print(json.dumps(out))
