"""Zoom lens, 8 elements, 29 to 77.4 mm, f/3.6 to 8.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d15
    1: (3.86, 11.29, 8.1),
    2: (7.3, 5.41, 27.36),
    3: (10.51, 2.33, 51.11),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 7.751511e-06, 6.8111723e-09, -1.0034564e-11),
    9: (0.0, 6.5326338e-05, 2.6245822e-07, -2.0965611e-09),
}  # fmt: skip


def rows(d4, d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-35.339, 1.5, 1.83481),  # 1
        (498.555, 3.15, None),
        (80.52, 4.0, 1.6968),
        (-26.542, d4, None),
        (-15.588, 3.09, 1.6968),  # 5
        (-59.742, 4.36, None),
        (18.388, 2.3, 1.80518),
        (12.206, 5.52, 1.58913),
        (-18.034, d9, None),
        (-28.577, 2.81, 1.80518),  # 10
        (-17.178, 0.1, None),
        (-60.034, 1.3, 1.7725),
        (-286.403, 3.64, None),
        (-13.114, 1.4, 1.83481),
        (-207.293, d15, None),  # 15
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
