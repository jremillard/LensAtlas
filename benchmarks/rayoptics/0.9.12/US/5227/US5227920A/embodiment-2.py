"""Zoom lens, 6 elements, 36.001 to 58.202 mm, f/4.01 to 6.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (9.406, 12.897712),
    2: (5.9394, 22.645115),
    3: (2.7944, 36.939853),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.0, 3.012e-05, 4.606e-07, -3.136e-09, 7.047e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (13.041, 1.8, 1.72),  # 1
        (22.562, 2.2, None),
        (-13.744, 1.3, 1.744),
        (13.553, 4.0, 1.5186),
        (-11.234, 1.0, None),  # 5
        (20.988, 2.0, 1.5168),
        (-56.402, d7, None),
        (-25.724, 2.1, 1.7495),
        (-15.133, 3.0, None),
        (-9.539, 1.2, 1.713),  # 10
        (-60.568, d11, None),  # 11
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
