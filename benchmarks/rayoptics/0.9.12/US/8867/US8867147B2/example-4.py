"""Wide-angle lens, 12 elements, 20.5 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d10
    1: (1e10, 1.05, 6.23),
    2: (591.96, 2.48, 4.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.558, -1.36385e-05, -2.7802e-08, -6.54972e-11, 5.23238e-14),
    4: (-1.2325, 2.45601e-05, 3.40714e-08, 1.25606e-10, -1.51997e-14),
    19: (-1.0, -1.35372e-05, -1.06042e-08, -1.45748e-11, 0.0),
}  # fmt: skip


def rows(d7, d10):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (63.744, 2.5, 1.6779),  # 1
        (15.5, 6.48, None),
        (34.255, 2.0, 1.741),
        (25.218, 10.88, None),
        (-57.486, 2.0, 1.49782),  # 5
        (38.579, 8.73, 1.8044),
        (-1431.273, d7, None),
        (53.305, 1.0, 1.83481),
        (37.094, 6.02, 1.62374),
        (507.844, d10, None),  # 10
        (0.0, 12.08, None),
        (258.113, 8.66, 1.49782),
        (-27.323, 1.0, 1.77279),
        (-85.607, 0.1, None),
        (27.957, 10.77, 1.49782),  # 15
        (-87.769, 4.29, None),
        (156.732, 5.08, 1.49782),
        (-69.917, 0.1, None),
        (-272.32, 1.0, 1.8061),
        (21.0, 9.47, 1.58913),  # 20
        (-75.047, 39.002482, None),  # 21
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
