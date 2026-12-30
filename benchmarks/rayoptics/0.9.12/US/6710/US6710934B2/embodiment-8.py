"""Zoom lens, 7 elements, 8.21 to 23.63 mm, f/2.82 to 5.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (19.93, 8.754, 2.719, 1.407819),
    2: (7.276, 17.626, 2.045, 1.408102),
    3: (2.497, 26.029, 1.811, 1.408917),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.708475, -3.04314e-06, 4.65971e-07, -2.29706e-08, 2.09566e-10),
    6: (-3.58538, -2.52737e-05, -5.45103e-06, -2.15667e-07, 4.32513e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (250.0, 1.5, 1.8043),  # 1
        (6.948, 2.33, None),
        (12.647, 2.49, 1.847),
        (46.07, d4, None),
        (0.0, 0.6, None),  # 5
        (10.21, 3.5, 1.5145),
        (-18.918, 0.29, None),
        (13.73, 2.37, 1.835),
        (-7.102, 0.6, 1.6727),
        (5.521, d10, None),  # 10
        (22.163, 2.55, 1.5168),
        (-40.6, d12, None),
        (0.0, 3.0, 1.5168),
        (0.0, d14, None),  # 14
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
