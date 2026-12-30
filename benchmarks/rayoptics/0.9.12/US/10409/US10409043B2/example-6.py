"""Zoom lens, 15 elements, 9.3 to 29.1 mm, f/1.8 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.46  # no value depends on it

POSITIONS = {  # d3, d13, d24, d26, d28
    1: (1.2, 25.66, 1.5, 5.1, 9.82),
    2: (10.52, 6.03, 1.61, 9.21, 16.26),
    3: (22.4, 1.5, 1.5, 13.32, 18.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 4.14925e-05, -1.40193e-07, 3.89689e-10, -2.54524e-13),
    13: (0.0, -1.53196e-05, -7.94859e-08, -1.88545e-11, -1.26565e-12),
    15: (0.0, -9.91269e-06, 7.57161e-08, 3.07024e-11, 0.0),
    16: (0.0, 3.48959e-05, 8.65483e-08, 0.0, 0.0),
    23: (0.0, -1.31286e-05, -1.33696e-07, 0.0, 0.0),
    24: (0.0, -2.92174e-06, -1.15116e-07, 6.91626e-11, 8.7823e-13),
    27: (0.0, -1.97816e-06, -1.62889e-08, 1.79202e-10, 0.0),
}  # fmt: skip


def rows(d3, d13, d24, d26, d28):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (50.656, 1.6, 1.94595),  # 1
        (37.84, 4.41, 1.804),
        (233.428, d3, None),
        (4632.762, 0.2, 1.56093),
        (109.44, 1.5, 1.83481),  # 5
        (11.704, 6.92, None),
        (-23.983, 1.0, 1.6968),
        (45.374, 0.84, None),
        (52.381, 4.25, 1.79504),
        (-21.378, 1.3, None),  # 10
        (-13.669, 0.0, None),
        (-13.669, 0.9, 1.7433),
        (-20.257, d13, None),
        (0.0, 0.8, None),
        (20.62, 3.77, 1.55332),  # 15
        (-59.068, 0.15, None),
        (73.847, 7.46, 1.80809),
        (-17.447, 0.9, 1.7552),
        (32.86, 2.95, None),
        (-133.34, 0.9, 1.84666),  # 20
        (22.909, 4.14, 1.49782),
        (-18.768, 0.5, None),
        (23.489, 2.71, 1.4971),
        (-70.0, d24, None),
        (75.36, 0.8, 1.59319),  # 25
        (20.437, d26, None),
        (29.723, 2.36, 1.4971),
        (2125.803, d28, None),
        (0.0, 0.5, 1.5168),
        (0.0, 1.11, None),  # 30
        (0.0, 1.59, 1.5168),
        (0.0, 0.3, None),
        (0.0, 0.7, 1.5168),
        (0.0, 0.7, None),  # 34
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
