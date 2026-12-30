"""Zoom lens, 6 elements, 30.63 to 59 mm, f/4 to 7.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (8.5, 8.142687),
    2: (3.93, 20.963999),
    3: (1.11, 36.216326),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.0001423, 2.211e-06, -1.207e-08, 0.0),
    10: (0.0, -4.668e-05, 5.764e-08, -8.369e-09, 3.325e-11),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (13.5, 1.87, 1.48749),  # 1
        (22.81, 0.57, None),
        (-109.42, 1.5, 1.638539),
        (68.62, 2.83, None),
        (75.32, 1.37, 1.805181),  # 5
        (21.7, 1.5, None),
        (27.26, 3.07, 1.622799),
        (-12.78, d8, None),
        (-29.86, 2.62, 1.647689),
        (-19.36, 4.43, None),  # 10
        (-10.23, 1.5, 1.719995),
        (-78.02, d12, None),  # 12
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
