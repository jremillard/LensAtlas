"""Zoom lens, 4 elements, 36 to 49 mm, f/5.6 to 7.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8
    1: (21.5, 10.349912),
    2: (14.8, 26.319696),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (3.69373, 1.5664e-05, -5.81988e-09, 5.35799e-14, 1.16529e-18),
    3: (2.01413, -1.90739e-05, 3.03073e-09, -2.45431e-14, -4.57696e-19),
    4: (19.8782, 2.33857e-05, -4.16131e-10, -1.80062e-15, 1.09292e-20),
}  # fmt: skip


def rows(d6, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (86.825, 0.8, 1.587),  # 1
        (13.855, 0.5, None),
        (10.423, 2.5, 1.492),
        (23.505, 4.0, None),
        (-56.928, 5.5, 1.713),  # 5
        (-13.458, d6, None),
        (-24.339, 1.0, 1.6727),
        (323.36, d8, None),  # 8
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
