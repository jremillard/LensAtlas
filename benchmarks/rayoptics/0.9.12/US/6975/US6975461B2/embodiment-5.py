"""Zoom lens, 11 elements, 8.04 to 37.98 mm, f/2.8 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.4  # no value depends on it

POSITIONS = {  # d3, d9, d15, d17, d21
    1: (0.6, 25.1, 8.44, 2.56, 0.7871163),
    2: (10.04, 12.25, 13.37, 2.52, 0.7889966),
    3: (14.2, 1.94, 22.34, 3.3, 0.7612526),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -0.00010366, 3.8203e-07, -7.0823e-08),
    12: (0.0, 1.3116e-05, 4.1745e-07, -6.6752e-08),
}  # fmt: skip


def rows(d3, d9, d15, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (28.813, 1.0, 1.84666),  # 1
        (20.678, 3.58, 1.6968),
        (1446.857, d3, None),
        (92.353, 0.9, 1.883),
        (8.763, 3.43, None),  # 5
        (-18.852, 0.8, 1.7725),
        (120.327, 0.36, None),
        (22.787, 2.57, 1.80518),
        (-49.198, d9, None),
        (0.0, 0.97, None),  # 10
        (13.052, 2.83, 1.58636),
        (-25.146, 0.1, None),
        (6.656, 2.8, 1.497),
        (11.622, 1.4, 1.84666),
        (4.942, d15, None),  # 15
        (17.34, 2.8, 1.58913),
        (-80.383, d17, None),
        (0.0, 1.6, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
