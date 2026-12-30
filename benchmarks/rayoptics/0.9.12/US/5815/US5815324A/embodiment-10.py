"""Zoom lens, embodiment 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7
    1: (5.901, 14.02148),
    2: (3.702, 24.69149),
    3: (2.0, 38.09333),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.00061174, 7.2822e-06, -1.1517e-06, 2.323e-08, -2.0122e-09, 1.7255e-10, 0.0),
    2: (0.0, 4.0939e-05, 5.2954e-07, 2.7879e-07, -1.5253e-08, -5.1615e-10, 4.6304e-11, 0.0),
    4: (0.0, 0.00016688, -1.2012e-06, 1.8079e-07, -1.8493e-09, -1.7535e-10, 2.146e-12, 6.0774e-14),
    5: (0.0, -7.1254e-05, 3.9805e-06, -1.9094e-07, 1.9794e-09, 4.9707e-11, -9.9695e-12, 0.0),
}  # fmt: skip


def rows(d3, d7):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (-29.846, 7.116, 1.4931),  # 1
        (-7.534, 2.0, None),
        (0.0, d3, None),
        (-15.132, 5.0, 1.62017),
        (-17.046, 3.4, None),  # 5
        (-8.0, 2.0, 1.70154),
        (-18.036, d7, None),  # 7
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
