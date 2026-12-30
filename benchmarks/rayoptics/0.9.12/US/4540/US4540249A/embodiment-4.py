"""Zoom lens, 12 elements, 21.5 to 40.43 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d23
    1: (27.79, 41.11),
    2: (0.45, 60.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.365e-05, 1.277e-09, 4.86e-11, 7e-14),
}  # fmt: skip


def rows(d8, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (64.0, 2.4, 1.78797),  # 1
        (25.0, 4.35, None),
        (32.377, 2.0, 1.49823),
        (20.597, 4.0, None),
        (52.0, 2.0, 1.78797),  # 5
        (23.391, 8.0, None),
        (30.761, 3.0, 1.72825),
        (73.742, d8, None),
        (66.015, 1.8, 1.66446),
        (-83.552, 1.0, None),  # 10
        (0.0, 2.0, None),
        (28.422, 3.0, 1.6223),
        (-19.165, 1.0, 1.79668),
        (33.767, 0.1, None),
        (21.715, 1.0, 1.54739),  # 15
        (16.01, 4.0, 1.54814),
        (-52.192, 3.1, None),
        (-41.838, 1.5, 1.80518),
        (25.09, 2.0, None),
        (-49.505, 3.5, 1.50137),  # 20
        (-18.307, 0.4, None),
        (323.983, 2.8, 1.51835),
        (-32.421, d23, None),  # 23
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
print(json.dumps(out))
