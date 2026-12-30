"""Zoom lens, 4 elements, 36.2 to 77.5 mm, f/3.6 to 7.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (13.003, 9.53221),
    2: (7.559, 25.424022),
    3: (3.85, 48.607409),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.02345, -0.00033474, -6.0425e-06, 1.1236e-07, 5.6836e-09, -7.5125e-10, -1.4727e-11, -2.1764e-12, -2.6297e-13, -2.9088e-14),
    2: (0.1103, -0.00029953, -5.4132e-06, 6.4104e-07, 8.3544e-08, 6.2675e-09, -2.0359e-11, -2.5639e-12, -2.8984e-13, -3.0917e-14),
    4: (0.2965, 3.4637e-05, -2.4973e-07, 8.7763e-08, 1.7228e-08, 1.6024e-09, 2.9245e-12, -7.0529e-13, -1.5113e-13, -2.0952e-14),
    5: (-0.02522, 8.1649e-05, -5.9969e-06, 5.8736e-07, 4.4158e-08, -1.8426e-09, -3.5058e-11, -1.5637e-12, 1.9821e-13, 5.9421e-14),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (23.106, 2.3, 1.5834),  # 1
        (12.604, 4.568, None),
        (39.982, 4.13, 1.51728),
        (-12.342, d4, None),
        (-42.405, 3.68, 1.493),  # 5
        (-24.822, 4.825, None),
        (-10.68, 1.0, 1.6968),
        (-49.657, d8, None),  # 8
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
