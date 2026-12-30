"""Zoom projection lens, 12 elements, 24.16 to 25.76 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d23
    1: (31.57, 1.75, 4.176241),
    2: (27.56, 5.76, 4.176197),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.268592, -1.02493e-07, -4.49139e-09, 3.55066e-12, -2.30194e-15),
}  # fmt: skip


def rows(d4, d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (52.178, 4.5, 1.49377),  # 1
        (32.5, 10.92, None),
        (58.0, 3.25, 1.60549),
        (26.329, d4, None),
        (32.35, 2.5, 1.51825),  # 5
        (22.634, 13.72, None),
        (58.34, 12.24, 1.81078),
        (-26.0, 2.5, 1.59911),
        (-590.775, 2.76, None),
        (0.0, 18.11, None),  # 10
        (-35.0, 2.6, 1.81265),
        (90.124, 10.62, 1.62509),
        (-41.13, 0.2, None),
        (-700.784, 6.41, 1.66153),
        (-64.763, d15, None),  # 15
        (129.863, 7.25, 1.62555),
        (-106.445, 6.09, None),
        (-38.847, 3.0, 1.81265),
        (-68.242, 0.2, None),
        (74.936, 11.04, 1.60549),  # 20
        (-128.91, 20.0, None),
        (0.0, 5.6, 1.492),
        (0.0, d23, None),  # 23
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
print(json.dumps(out))
