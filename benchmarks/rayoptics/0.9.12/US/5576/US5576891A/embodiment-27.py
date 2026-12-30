"""Zoom lens, 7 elements, 39.13 to 101.915 mm, f/4.6 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (16.11, 6.994715),
    2: (7.71, 31.01407),
    3: (2.5, 69.81518),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-8.12342, -1.53469e-05, -5.12555e-08, -3.74477e-10, -3.24038e-12),
    10: (0.40866, -7.12913e-06, -1.57131e-07, 1.3647e-09, -9.3187e-12),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (13.481, 2.05, 1.60342),  # 1
        (20.084, 1.97, None),
        (-16.014, 1.5, 1.883),
        (21.455, 3.86, 1.58913),
        (-18.712, 0.1, None),  # 5
        (46.331, 3.73, 1.58913),
        (-18.139, 0.5, None),
        (0.0, d8, None),
        (-93.424, 3.41, 1.702),
        (-19.861, 2.3, None),  # 10
        (-14.289, 1.5, 1.7725),
        (-392.408, 3.18, None),
        (-19.337, 1.8, 1.48749),
        (-40.376, d14, None),  # 14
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
