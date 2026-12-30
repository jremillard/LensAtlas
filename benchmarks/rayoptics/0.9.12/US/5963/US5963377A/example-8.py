"""Zoom lens, 14 elements, 5.1 to 14.5 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.25  # no value depends on it

POSITIONS = {  # d8, d14, d18, d24, d28
    1: (14.789, 0.124, 0.881, 0.5, 0.499448),
    2: (4.776, 0.689, 1.02, 1.886, 0.497233),
    3: (0.1, 1.51, 0.407, 3.716, 0.496619),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.00019255, -1.2851e-05, 2.6328e-07, -6.077e-09, -3.6334e-10),
    28: (0.0, 1.5312e-05, -0.0014818, 6.4907e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d14, d18, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (18.854, 0.16, 1.7725),  # 1
        (5.77, 1.042, None),
        (10.89, 0.16, 1.80741),
        (10.646, 0.1, None),
        (10.738, 0.16, 1.7725),  # 5
        (7.772, 0.623, None),
        (7.776, 0.854, 1.84666),
        (14.154, d8, None),
        (6.775, 0.16, 1.834),
        (3.433, 1.228, 1.6968),  # 10
        (-9.445, 0.16, 1.75),
        (-68.305, 0.1, None),
        (4.158, 1.88, 1.618),
        (4.709, d14, None),
        (0.0, 0.151, None),  # 15
        (-11.068, 0.321, 1.80518),
        (-3.57, 0.16, 1.7495),
        (5.723, d18, None),
        (6.511, 1.051, 1.671),
        (-4.877, 0.1, None),  # 20
        (6.831, 0.73, 1.67),
        (56.469, 0.406, None),
        (-3.881, 0.16, 1.7552),
        (19.942, d24, None),
        (0.0, 4.0, 1.5168),  # 25
        (0.0, 0.5, None),
        (0.0, 2.0, 1.5168),
        (-4.0, d28, None),  # 28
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
