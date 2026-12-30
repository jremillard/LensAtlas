"""Zoom lens, 11 elements, 29.1 to 131.0002 mm, f/3.975 to 7.688. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16, d20
    1: (31.05, 24.95, 1.0, 3.2419, 38.417846),
    2: (16.1816, 8.0674, 1.716, 3.2148, 69.024615),
    3: (11.7, 1.0, 2.9034, 1.6632, 110.106902),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.7343e-06, -6.6012e-09, 1.1178e-12, 5.3972e-16, 0.0),
    3: (0.0, -3.6323e-06, 1.8262e-08, -1.9739e-11, 1.4953e-14, 0.0),
    7: (0.0, -3.5896e-06, 2.3576e-09, -3.2484e-11, 2.5204e-14, 0.0),
    11: (0.0, 3.7474e-06, 8.3047e-09, -1.7961e-10, 9.4037e-14, 0.0),
    18: (0.0, 4.6802e-05, 1.4362e-07, 1.2427e-10, 5.1066e-12, 5.976e-15),
}  # fmt: skip


def rows(d4, d7, d12, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (92.8815, 6.0, 1.7859),  # 1
        (663.069, 1.0, None),
        (205.0203, 1.7, 1.7725),
        (23.4692, d4, None),
        (33.3683, 8.15, 1.6727),  # 5
        (-24.5633, 1.7, 1.7859),
        (38.2993, d7, None),
        (33.5019, 1.5, 1.80518),
        (14.8596, 6.5, 1.7725),
        (816.683, 0.15, None),  # 10
        (19.5734, 4.7, 1.497),
        (-72.5284, d12, None),
        (0.0, 1.1, None),
        (-63.0566, 3.5, 1.84666),
        (-14.0979, 1.44, 1.801),  # 15
        (27.5469, d16, None),
        (41.4504, 1.5, 1.72916),
        (46.4736, 0.15, None),
        (16.349, 1.6, 1.48749),
        (18.8579, d20, None),  # 20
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
