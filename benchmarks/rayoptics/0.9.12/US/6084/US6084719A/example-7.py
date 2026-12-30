"""Zoom projection lens, 10 elements, 24.34 to 25.75 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d22
    1: (42.27, 1.0, 20.804973),
    2: (39.12, 4.14, 20.705242),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.725606, 3.8441e-07, -1.38715e-09, 1.95979e-14, -5.78715e-17),
}  # fmt: skip


def rows(d6, d14, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (54.0, 4.5, 1.49377),  # 1
        (32.5, 7.93, None),
        (51.819, 4.4, 1.7357),
        (28.961, 6.82, None),
        (46.833, 3.5, 1.51793),  # 5
        (30.561, d6, None),
        (46.08, 5.17, 1.82565),
        (-274.595, 0.1, None),
        (0.0, 18.11, None),
        (-41.0, 2.6, 1.81419),  # 10
        (42.095, 13.07, 1.54858),
        (-42.735, 0.1, None),
        (144.501, 10.78, 1.62556),
        (-72.394, d14, None),
        (107.729, 5.53, 1.69799),  # 15
        (-454.73, 7.25, None),
        (-41.973, 3.0, 1.8125),
        (-95.146, 0.2, None),
        (82.955, 11.97, 1.69372),
        (-138.603, 3.0, None),  # 20
        (0.0, 5.6, 1.492),
        (0.0, d22, None),  # 22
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
print(json.dumps(out))
