"""Zoom projection lens, 14 elements, 15.92 to 30.86 mm, f/2.29 to 3.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d11, d23, d27
    1: (1.04, 26.26, 34.0, 0.4864012),
    2: (5.08, 9.45, 46.77, 0.4878176),
    3: (1.04, 1.07, 59.18, 0.494618),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-27.1043, 4.69771e-05, -1.08317e-07, 5.78642e-10, -1.69413e-12, 3.57324e-15),
    18: (-8.65906, 2.51617e-05, 1.06701e-08, -3.55343e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (218.798, 2.5, 1.5168),  # 1
        (-282.219, d2, None),
        (65.976, 2.0, 1.8061),
        (13.044, 5.02, None),
        (-81.652, 1.8, 1.8042),  # 5
        (22.846, 4.41, 1.78472),
        (-62.583, 3.86, None),
        (-13.373, 5.75, 1.8042),
        (-27.903, 0.2, None),
        (278.953, 2.88, 1.6968),  # 10
        (-55.288, d11, None),
        (27.448, 5.38, 1.497),
        (-115.703, 0.2, None),
        (37.901, 3.2, 1.497),
        (149.816, 8.22, None),  # 15
        (-32.155, 1.0, 1.8061),
        (19.651, 5.07, 1.58313),
        (-125.719, 0.2, None),
        (34.596, 6.04, 1.56732),
        (-29.451, 0.2, None),  # 20
        (-136.481, 1.2, 1.7859),
        (20.45, 8.66, 1.48749),
        (-28.966, d23, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.63, None),  # 25
        (0.0, 3.0, 1.48745),
        (0.0, d27, None),  # 27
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
