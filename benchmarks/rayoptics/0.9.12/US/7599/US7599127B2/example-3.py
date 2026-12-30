"""Zoom lens, 5 elements, 5.07 to 14.3 mm, f/3.05 to 5.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (15.3719, 7.44162, 1.000422),
    2: (7.60094, 10.86533, 1.000692),
    3: (2.93235, 16.68123, 1.001325),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.7574, 0.0018211, -3.2523e-05, 1.4501e-06, -3.2594e-08),
    5: (-1.6195, 0.00075299, -3.8856e-06, -1.6801e-08, 1e-16),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (86.1156, 1.3, 1.8061),  # 1
        (4.3116, 2.0, None),
        (8.0822, 1.4, 1.808095),
        (18.7618, d4, None),
        (5.2613, 2.6, 1.58913),  # 5
        (-180.3166, 0.4, None),
        (0.0, 0.4, None),
        (12.6651, 0.8, 1.84666),
        (4.5143, 0.3, None),
        (8.0269, 1.9, 1.54072),  # 10
        (-16.4446, d11, None),
        (0.0, 1.703, 1.54437),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, d15, None),  # 15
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
