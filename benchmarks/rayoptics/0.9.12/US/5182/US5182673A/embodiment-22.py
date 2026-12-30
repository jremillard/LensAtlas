"""Zoom lens, 9 elements, 36 to 102.003 mm, f/2.63 to 5.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (27.358, 7.088154),
    2: (10.697, 17.01637),
    3: (0.8, 33.73472),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.60524, -8.41201e-06, -4.54269e-08, -6.7602e-11, -4.71001e-14),
    16: (-0.430238, 4.45948e-06, 4.99207e-08, -2.99869e-10, 6.45541e-13),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-80.625, 1.0, 1.835),  # 1
        (36.529, 2.131, None),
        (40.705, 4.001, 1.84666),
        (167.08, d4, None),
        (19.892, 7.009, 1.56732),  # 5
        (1438.27, 0.8, None),
        (21.525, 4.373, 1.5168),
        (-91.736, 0.296, None),
        (-67.62, 1.0, 1.8503),
        (14.686, 4.968, 1.48749),  # 10
        (-51.789, 3.128, None),
        (0.0, 13.525, None),
        (11325.127, 5.607, 1.76182),
        (-15.908, 1.0, 1.883),
        (-89.201, 5.803, None),  # 15
        (-12.652, 1.0, 1.4879),
        (-71.74, d17, None),  # 17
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
