"""Zoom lens, 16 elements, 24.715 to 116.18 mm, f/3.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d19, d23, d29
    1: (2.1645, 19.9929, 2.9356, 16.9818, 38.285844),
    2: (22.0508, 7.1483, 15.934, 3.9834, 51.284459),
    3: (34.6978, 3.2832, 18.9269, 0.9905, 54.277357),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-3.9054, 4.5547e-06, -4.3828e-09, -3.8574e-11, 7.1398e-14, 1.2504e-16),
    18: (-0.022, -1.1742e-06, 1.8701e-08, -3.8781e-10, 2.792e-12, -3.9268e-15),
}  # fmt: skip


def rows(d5, d14, d19, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (216.4404, 1.9, 1.84666),  # 1
        (64.189, 7.0, 1.755),
        (41868.083, 0.1, None),
        (49.2996, 4.85, 1.804),
        (114.2131, d5, None),  # 5
        (96.1218, 0.04, 1.55389),
        (85.6443, 1.35, 1.83481),
        (13.3745, 6.55, None),
        (-50.035, 0.9, 1.83481),
        (39.7947, 0.1, None),  # 10
        (25.5984, 5.5, 1.78472),
        (-28.1577, 0.11, None),
        (-26.6982, 0.9, 1.83481),
        (-10125.281, d14, None),
        (32.5433, 0.8, 1.80518),  # 15
        (18.448, 4.7, 1.49782),
        (-32.0248, 0.5, None),
        (27.2447, 3.0, 1.513419),
        (137.0245, d19, None),
        (-74.9109, 2.25, 1.84666),  # 20
        (-19.8416, 0.06, None),
        (-19.1953, 0.8, 1.83481),
        (84.8898, d23, None),
        (124.4234, 6.45, 1.49782),
        (-25.2886, 0.1, None),  # 25
        (76.957, 4.7, 1.48749),
        (-51.0732, 4.3, None),
        (-22.8139, 1.1, 1.84666),
        (-66.6924, d29, None),  # 29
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
