"""Zoom lens, 5 elements, 9 to 18.03 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.45  # no value depends on it

POSITIONS = {  # d2, d4, d5, d11
    1: (33.629, 1.497, 6.813, 13.525874),
    2: (13.948, 7.644, 4.985, 15.353677),
    3: (2.334, 14.712, 2.65, 17.688559),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -6.2631e-06, -1.9157e-06, 3.7725e-08),
}  # fmt: skip


def rows(d2, d4, d5, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (47.4524, 1.0, 1.6968),  # 1
        (15.857, d2, None),
        (27.9744, 2.2977, 1.72916),
        (-254.0406, d4, None),
        (0.0, d5, None),  # 5
        (19.3522, 1.5, 1.7725),
        (-20.0595, 0.8, None),
        (-10.019, 1.0, 1.7847),
        (16.9956, 1.0024, None),
        (53.6906, 2.069, 1.8044),  # 10
        (-10.4714, d11, None),  # 11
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
