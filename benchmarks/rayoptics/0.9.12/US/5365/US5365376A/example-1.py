"""Zoom lens, 6 elements, 36.2 to 101.5 mm, f/4.1 to 8.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d8, d12
    1: (2.0, 8.32, 16.65, 6.785321),
    2: (1.18, 8.14, 7.09, 32.45783),
    3: (1.93, 7.38, 2.51, 66.91776),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.43765e-05, -2.81409e-07, -1.36697e-09, -9.28334e-12),
    7: (0.0, 1.4044e-05, 5.14255e-08, 0.0, 0.0),
    10: (0.0, -3.21458e-05, -1.00841e-07, -2.99727e-10, -3.58134e-12),
}  # fmt: skip


def rows(d2, d4, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (50.0, 1.5, 1.60311),  # 1
        (45.651, d2, None),
        (24.178, 1.5, 1.7725),
        (19.52, d4, None),
        (95.414, 5.0, 1.497),  # 5
        (-9.695, 1.5, 1.834),
        (-12.299, 1.0, None),
        (0.0, d8, None),
        (-68.986, 3.5, 1.59551),
        (-26.5, 4.64, None),  # 10
        (-13.971, 1.7, 1.6968),
        (206.234, d12, None),  # 12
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
