"""Zoom lens, 7 elements, 39.137 to 101.838 mm, f/4.6 to 8.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (15.92, 7.001396),
    2: (7.63, 30.711969),
    3: (2.5, 68.891238),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (11.23828, -2.90313e-05, 0.0, 0.0, -1.01875e-12),
    10: (0.39653, -6.06292e-06, -1.33434e-07, 9.64736e-10, -6.83045e-12),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (13.612, 2.18, 1.56732),  # 1
        (23.137, 1.98, None),
        (-17.968, 1.5, 1.835),
        (13.65, 4.75, 1.58913),
        (-22.258, 0.21, None),  # 5
        (43.816, 3.5, 1.58313),
        (-18.685, 0.5, None),
        (0.0, d8, None),
        (-82.39, 3.4, 1.70154),
        (-19.288, 2.28, None),  # 10
        (-14.044, 1.5, 1.7433),
        (-353.57, 3.15, None),
        (-19.282, 1.8, 1.5168),
        (-42.958, d14, None),  # 14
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
