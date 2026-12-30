"""Zoom lens, 8 elements, 38.9 to 131 mm, f/5.52 to 12.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d16
    1: (2.0, 9.71, 7.095895),
    2: (6.44212, 5.01726, 22.612279),
    3: (10.56895, 0.95, 54.26418),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.9607e-06, -7.3702e-08, 1.4985e-09, -1.4135e-11),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    10: (0.0, 4.3785e-05, -2.2319e-06, 2.7917e-08, -2.5374e-10),
    11: (0.0, 0.00012373, -3.415e-06, 1.2137e-07, -1.2989e-09),
    15: (0.0, 2.8188e-05, 1.0906e-06, -1.1822e-08, 1.0684e-10),
}  # fmt: skip


def rows(d4, d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (10.9328, 2.5, 1.48749),  # 1
        (-39.2551, 0.1, None),
        (-42.3641, 1.0, 1.8044),
        (79.7481, d4, None),
        (-16.1092, 1.1765, 1.788),  # 5
        (-21.3362, 0.735, None),
        (0.0, 1.7308, None),
        (29.5907, 0.3504, 1.7859),
        (9.8792, 3.3513, 1.57099),
        (-17.8029, d10, None),  # 10
        (-8.7279, 0.75, 1.7725),
        (-52.0458, 0.0, None),
        (-52.0458, 3.88, 1.72825),
        (-13.6204, 0.45, None),
        (-11.6124, 1.5, 1.7725),  # 15
        (-32.3823, d16, None),  # 16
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
