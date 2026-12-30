"""Zoom lens, 5 elements, 39.18 to 102 mm, f/4 to 8.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9
    1: (4.02, 18.93, 9.342919),
    2: (12.34, 10.58, 30.741084),
    3: (16.26, 6.67, 51.935115),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -2.94363e-06, -1.16804e-08, 1.93023e-11),
    5: (0.0, -0.000136991, -4.11833e-07, -2.62701e-08),
    7: (0.0, -3.09498e-05, -5.30566e-07, 8.3814e-09),
    9: (0.0, -2.9431e-05, 4.48673e-08, -2.22366e-10),
}  # fmt: skip


def rows(d4, d7, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-45.291, 1.5, 1.80518),  # 1
        (-92.81, 0.2, None),
        (18.554, 4.15, 1.51633),
        (168.127, d4, None),
        (-22.329, 1.5, 1.80518),  # 5
        (-33.438, 5.5, 1.62374),
        (-12.452, d7, None),
        (-14.559, 1.5, 1.72916),
        (-85.136, d9, None),  # 9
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
