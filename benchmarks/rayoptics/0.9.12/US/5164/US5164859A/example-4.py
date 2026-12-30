"""Zoom lens, 9 elements, 28.9 to 68 mm, f/3.5 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (13.03, 8.55),
    2: (3.68, 52.4),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 5.1790684e-05, 4.7086556e-09, 1.2883048e-08),
    11: (0.0, 7.8338341e-05, 2.6399271e-07, -1.7053536e-09),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (142.505, 1.2, 1.73077),  # 1
        (23.815, 3.71, None),
        (-17.502, 1.1, 1.83481),
        (-88.112, 0.5, None),
        (36.799, 5.71, 1.68893),  # 5
        (-53.58, 0.7, None),
        (16.957, 4.58, 1.48749),
        (-11.382, 1.3, 1.80518),
        (-17.174, 0.1, None),
        (-126.722, 1.5, 1.49186),  # 10
        (-36.28, d11, None),
        (-27.954, 2.71, 1.80518),
        (-16.018, 3.16, None),
        (-13.373, 1.35, 1.834),
        (-22.778, 1.5, None),  # 15
        (-14.705, 1.4, 1.834),
        (-65.466, d17, None),  # 17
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
