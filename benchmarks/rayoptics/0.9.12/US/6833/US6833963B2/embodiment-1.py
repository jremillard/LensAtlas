"""Zoom lens, 10 elements, 39 to 216 mm, f/5.8 to 13.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d11, d16
    1: (2.5, 4.67, 13.37, 9.358128),
    2: (13.15, 1.5, 7.01, 35.179147),
    3: (17.46, 0.67, 2.7, 103.924797),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 6.566e-05, 1.2786e-08, 0.0),
    12: (0.0, 7.8841e-05, 1.6927e-07, 2.8749e-09),
}  # fmt: skip


def rows(d5, d8, d11, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-26.05, 1.0, 1.69912),  # 1
        (100.0, 2.63, 1.8467),
        (-46.344, 0.1, None),
        (62.475, 3.0, 1.497),
        (-47.854, d5, None),  # 5
        (-30.848, 1.2, 1.83481),
        (16.705, 4.8, 1.84666),
        (94.817, d8, None),
        (13.544, 1.4, 1.84666),
        (9.324, 6.22, 1.58636),  # 10
        (-29.98, d11, None),
        (-110.471, 2.8, 1.58547),
        (-29.129, 4.14, None),
        (-9.916, 1.0, 1.74038),
        (200.0, 2.1, 1.84666),  # 15
        (-234.464, d16, None),  # 16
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
