"""Zoom lens, 10 elements, 6.33 to 17.89 mm, f/3.59 to 3.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d16, d19, d23
    1: (1.0, 9.94, 4.57, 2.13, 0.013536),
    2: (8.87, 2.07, 2.28, 4.42, 0.016021),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.294346, -3.0695788e-05, 2.3647524e-06, 6.0199312e-07, -5.491052e-09),
    16: (0.000703, 0.00028737843, 6.784671e-06, 2.5669079e-07, 1.1245649e-08),
    20: (0.0674416, -0.00031175357, -8.5756296e-06, -1.4590651e-07, 8.3095512e-09),
    21: (-0.44731, 0.00015628491, -1.4461873e-05, 4.4540426e-07, -2.0065553e-08),
}  # fmt: skip


def rows(d8, d13, d16, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (43.1355, 0.85, 1.92286),  # 1
        (15.0, 2.57, None),
        (0.0, 11.0, 1.83481),
        (0.0, 0.1, None),
        (24.6808, 3.0, 1.755),  # 5
        (-41.3945, 0.1, None),
        (21.9558, 2.16, 1.72916),
        (63.5755, d8, None),
        (-27.8884, 0.6, 1.816),
        (7.0788, 1.26, None),  # 10
        (-18.0172, 0.61, 1.48749),
        (7.2293, 1.78, 1.84666),
        (36.1327, d13, None),
        (0.0, 0.5, None),
        (7.6985, 1.81, 1.50842),  # 15
        (-41.4842, d16, None),
        (8.968, 0.79, 1.92286),
        (5.13, 2.73, 1.48749),
        (-18.6249, d19, None),
        (-29.4777, 1.1, 1.56865),  # 20
        (133.6135, 7.4, None),
        (0.0, 1.0, 1.5168),
        (0.0, d23, None),  # 23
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
