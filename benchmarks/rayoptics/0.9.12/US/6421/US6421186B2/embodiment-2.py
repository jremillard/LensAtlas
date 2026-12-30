"""Zoom lens, 8 elements, 39 to 140 mm, f/5.3 to 12.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d15
    1: (2.58, 13.23, 9.14),
    2: (2.3, 6.34, 34.2),
    3: (2.02, 1.99, 90.6),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 7.141e-05, 1.977e-07, 3.589e-09),
}  # fmt: skip


def rows(d5, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (24.518, 2.3, 1.55234),  # 1
        (-296.557, 1.03, None),
        (-17.83, 1.2, 1.8046),
        (19.584, 2.56, 1.7287),
        (-68.966, d5, None),  # 5
        (-219.35, 2.62, 1.48749),
        (-15.969, 0.1, None),
        (111.163, 3.26, 1.49877),
        (-11.101, 1.1, 1.804),
        (-19.45, 1.0, None),  # 10
        (0.0, d11, None),
        (-42.253, 2.53, 1.58547),
        (-22.886, 4.17, None),
        (-10.292, 1.4, 1.69),
        (-86.931, d15, None),  # 15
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
