"""Camera lens, 10 elements, 0.593 mm, f/3.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.03  # no value depends on it

POSITIONS = {  # object distance, d5, d7
    1: (12.0, 0.3, 0.87),
    2: (2.3, 0.73415, 0.43585),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-3.9794, 1.7134, -3.73, 7.508, -5.6418, -1.6099e-08),
    6: (0.0, -0.12803, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -0.10352, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d7):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, 1.883),  # 1
        (0.6059, 0.5726, None),
        (-2.2791, 0.3, 1.7725),
        (2.2, 0.6, 1.84666),
        (-5.1712, d5, None),  # 5
        (1.1177, 0.5146, 1.51633),
        (1.2614, d7, None),
        (2.4878, 0.38, 1.72916),
        (0.0, 0.1, None),
        (0.0, 0.1, None),  # 10
        (1.7, 0.25, 1.80518),
        (1.0712, 0.5, 1.497),
        (0.0, 0.2, None),
        (1.4815, 0.7, 1.497),
        (-0.9675, 0.4036, 1.883),  # 15
        (-9.2037, 0.2, None),
        (0.0, 0.4, 1.494),
        (0.0, 0.7801, None),
        (1.6195, 0.6259, 1.6968),
        (0.0, 0.3, 1.51633),  # 20
        (0.0, 0.0264, None),  # 21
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
