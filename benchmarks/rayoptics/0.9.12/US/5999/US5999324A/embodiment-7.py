"""Zoom lens, 14 elements, 6.9 to 41.6 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d13, d20, d26, d30
    1: (0.55, 2.537, 1.2, 3.3, 1.165464),
    2: (5.665, 1.547, 0.61, 7.68, 1.1618),
    3: (9.859, 0.35, 0.37, 10.447, 1.153908),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 0.00024608, 0.00015327, -4.9879e-05, 6.1788e-06, -2.7828e-07),
    23: (0.0, -0.005935, 0.00040581, -0.00021348, 5.0637e-06, 1.7793e-06),
    24: (0.0, 0.00021671, 0.00060883, -9.5912e-05, -1.4691e-06, 1.0474e-06),
}  # fmt: skip


def rows(d5, d13, d20, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (33.615, 0.4, 1.84666),  # 1
        (14.109, 1.84, 1.6172),
        (-59.729, 0.05, None),
        (10.291, 1.2, 1.6228),
        (25.185, d5, None),  # 5
        (25.185, 0.3, 1.7545),
        (2.603, 1.1, None),
        (-12.769, 0.24, 1.7545),
        (9.194, 0.04, None),
        (4.737, 1.05, 1.8335),  # 10
        (-163.921, 0.4, None),
        (-5.633, 0.25, 1.6968),
        (73.561, d13, None),
        (0.0, 1.1, None),
        (5.23, 1.7, 1.51823),  # 15
        (-20.825, 0.05, None),
        (5.598, 1.85, 1.51742),
        (-8.354, 0.45, None),
        (-4.499, 0.3, 1.84666),
        (27.274, d20, None),  # 20
        (5.444, 2.05, 1.51742),
        (-4.493, 0.65, None),
        (-6.624, 0.3, 1.801),
        (6.83, 0.3, None),
        (4.576, 1.15, 1.5927),  # 25
        (50.278, d26, None),
        (0.0, 4.3, 1.5168),
        (0.0, 3.2, None),
        (0.0, 1.0, 1.5168),
        (-15.385, d30, None),  # 30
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
