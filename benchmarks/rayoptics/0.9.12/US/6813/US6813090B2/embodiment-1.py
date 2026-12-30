"""Zoom lens, 9 elements, 38.5 to 135 mm, f/5.4 to 12.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d15
    1: (2.5, 12.78, 8.583122),
    2: (11.0, 7.22, 26.079522),
    3: (17.45, 3.0, 60.329282),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 8.0148e-05, -4.5857e-07, 0.0),
    11: (0.0, 0.00015344, -1.0688e-06, 2.1325e-08),
}  # fmt: skip


def rows(d4, d10, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-28.201, 1.5, 1.85),  # 1
        (-45.754, 0.1, None),
        (31.27, 3.35, 1.62218),
        (-78.55, d4, None),
        (-17.221, 1.5, 1.883),  # 5
        (17.221, 3.2, 1.81768),
        (-67.56, 0.2, None),
        (15.383, 1.5, 1.84666),
        (9.537, 3.9, 1.58636),
        (-16.6, d10, None),  # 10
        (-134.547, 2.3, 1.58547),
        (-37.323, 2.78, None),
        (-9.348, 1.5, 1.80825),
        (152.608, 2.7, 1.84506),
        (-68.043, d15, None),  # 15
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
