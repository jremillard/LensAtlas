"""Camera lens, 8 elements, 0.704 mm, f/3.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.035  # no value depends on it

POSITIONS = {  # object distance, d4, d6
    1: (15.0, 0.265, 1.2333),
    2: (1.73, 1.03032, 0.46798),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.0, 0.03538, 0.0, 0.07105),
    5: (0.0, -0.01583, 0.042282, 0.016255),
    15: (0.0, 0.0021314, 0.010242, 0.0),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.25, 1.883),  # 1
        (0.7856, 0.65, None),
        (0.0, 0.4, 1.494),
        (0.0, d4, None),
        (1.9309, 0.4597, 1.497),  # 5
        (2.8631, d6, None),
        (8.2193, 0.5563, 1.72825),
        (-0.8058, 0.3, 1.816),
        (-2.4732, 0.1, None),
        (0.0, 0.6013, None),  # 10
        (9.1375, 0.4871, 1.497),
        (-2.2107, 0.257, 1.80518),
        (1.671, 0.6818, 1.497),
        (-1.7198, 0.1, None),
        (2.9755, 0.5709, 1.497),  # 15
        (-5.8213, 0.6, None),
        (0.0, 3.2, 1.883),
        (0.0, 0.3, 1.51633),
        (0.0, 0.0263, None),  # 19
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
