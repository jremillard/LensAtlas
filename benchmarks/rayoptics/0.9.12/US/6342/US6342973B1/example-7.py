"""Zoom lens, 10 elements, 1 to 24.9113 mm, f/1.65 to 2.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d19
    1: (0.3162, 11.0081, 2.6712, 2.2819, 0.2999692),
    2: (9.2472, 2.0772, 1.5394, 3.4015, 0.2997673),
    3: (10.3843, 0.94, 3.1133, 1.8534, 0.2996867),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -0.0014195, -0.00023081, 4.8138e-05, -1.7041e-06),
    17: (0.0, 0.006803, -0.0026445, 0.0015822, -0.00036792),
}  # fmt: skip


def rows(d5, d10, d13, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (19.9159, 0.4161, 1.84666),  # 1
        (10.2832, 1.8435, 1.48749),
        (-76.4666, 0.0832, None),
        (9.5273, 1.1982, 1.7725),
        (28.8296, d5, None),  # 5
        (19.2339, 0.2497, 1.834),
        (2.0061, 1.2304, None),
        (-6.3905, 0.2497, 1.5168),
        (2.4675, 0.7481, 1.84666),
        (8.2039, d10, None),  # 10
        (0.0, 0.5409, None),
        (5.9779, 0.554, 1.58313),
        (-40.9226, d13, None),
        (4.7468, 0.5431, 1.7725),
        (77.5906, 0.7868, 1.84666),  # 15
        (3.3962, 1.0403, 1.58313),
        (-5.7463, d17, None),
        (0.0, 0.9782, 1.5168),
        (0.0, d19, None),  # 19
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
