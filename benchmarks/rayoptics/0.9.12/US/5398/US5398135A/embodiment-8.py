"""Zoom lens, 7 elements, 38.7 to 103 mm, f/4.6 to 9.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (14.56, 7.702893),
    2: (7.92, 29.67726),
    3: (3.8, 65.9672),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.806941, 1.01904e-05, 8.11086e-09, 4.56499e-10, 1.90477e-11),
    10: (0.271475, -1.00207e-05, 2.81384e-07, -6.01397e-09, 3.81967e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (19.13, 2.42, 1.53524),  # 1
        (60.209, 1.6, None),
        (-17.91, 3.24, 1.883),
        (68.412, 1.53, None),
        (56.321, 3.38, 1.487),  # 5
        (-20.371, 0.1, None),
        (36.311, 3.24, 1.48749),
        (-20.374, d8, None),
        (-63.725, 2.99, 1.55376),
        (-17.324, 2.28, None),  # 10
        (-15.797, 1.5, 1.755),
        (-239.522, 3.82, None),
        (-13.15, 1.5, 1.48749),
        (-30.996, d14, None),  # 14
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
