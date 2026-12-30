"""Fast two-group zoom lens for day and night cameras, 2.56-12.08 mm, f/1.36, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.13  # no value depends on it

POSITIONS = {  # d8, d17
    1: (32.9, 4.21),
    2: (4.24, 18.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.2471, 4.1001e-05, 1.0856e-06, 2.2189e-08, -8.0602e-10),
    10: (0.7027, 0.00028103, 1.5442e-07, 3.9607e-08, -1.3615e-09),
}  # fmt: skip


def rows(d8, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (16.27, 1.0, 1.7725),  # 1
        (8.57, 4.4, None),
        (18.14, 0.9, 1.755),
        (7.53, 4.12, None),
        (-24.55, 0.9, 1.71299),  # 5
        (18.63, 0.58, None),
        (15.89, 2.44, 1.84665),
        (339.19, d8, None),
        (10.06, 3.76, 1.56867),
        (-30.75, 0.1, None),  # 10
        (18.32, 0.8, 1.80609),
        (7.15, 5.5, 1.497),
        (-12.18, 0.1, None),
        (11.25, 1.29, 1.80517),
        (6.93, 2.0, None),  # 15
        (0.0, 4.0, 1.5168),
        (0.0, d17, None),  # 17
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
