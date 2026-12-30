"""Zoom lens, 14 elements, 18.4 to 27.3 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.92  # no value depends on it

POSITIONS = {  # d7, d12, d15, d24
    1: (9.147, 6.616, 8.058, 50.195679),
    2: (2.641, 10.597, 4.076, 57.570693),
    3: (0.502, 12.842, 1.832, 61.725764),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.5694e-05, -1.1607e-08, 1.8735e-11, 2.8146e-14),
}  # fmt: skip


def rows(d7, d12, d15, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (48.498, 1.8, 1.86994),  # 1
        (15.829, 11.0, None),
        (-48.419, 1.5, 1.84042),
        (479.543, 13.69, None),
        (42.228, 4.3, 1.69911),  # 5
        (-30.868, 1.3, 1.90265),
        (218.115, d7, None),
        (44.084, 1.5, 1.80384),
        (18.238, 4.0, 1.4645),
        (-110.754, 0.1, None),  # 10
        (36.956, 4.0, 1.51454),
        (-48.126, d12, None),
        (-36.432, 3.0, 1.7847),
        (-16.787, 1.5, 1.7481),
        (164.469, d15, None),  # 15
        (21.601, 2.5, 1.51835),
        (37.689, 1.0, None),
        (23.788, 2.0, 1.80458),
        (19.149, 3.7, None),
        (-285.297, 4.0, 1.51454),  # 20
        (-23.565, 0.2, None),
        (115.249, 7.0, 1.49782),
        (-16.557, 1.5, 1.80458),
        (-43.42, d24, None),  # 24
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
