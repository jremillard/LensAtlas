"""Camera lens, 8 elements, 0.574 mm, f/3.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.029  # no value depends on it

POSITIONS = {  # object distance, d5, d7
    1: (12.0, 0.31, 0.84053),
    2: (2.3, 0.7576, 0.39293),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-3.9151, 1.8116, -3.8819, 7.7408, -6.1502, -1.6103e-08),
}  # fmt: skip


def rows(d5, d7):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.25, 1.883),  # 1
        (0.5867, 0.7292, None),
        (-2.9628, 0.25, 1.7725),
        (1.8141, 0.64, 1.84666),
        (-3.6936, d5, None),  # 5
        (1.4089, 0.5984, 1.6516),
        (1.5806, d7, None),
        (0.0, 0.1, None),
        (3.0016, 0.33, 1.497),
        (-2.8548, 0.2, None),  # 10
        (3.227, 0.5193, 1.497),
        (-0.95, 0.5877, 1.84666),
        (-1.986, 0.2, None),
        (0.0, 0.4, 1.51633),
        (0.0, 1.8314, None),  # 15
        (1.499, 0.4755, 1.6516),
        (0.0, 0.3, 1.51633),
        (0.0, 0.0256, None),  # 18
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
