"""Zoom lens, 16 elements, 28.8 to 194 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d20, d28, d30
    1: (1.5, 6.1351, 47.5617, 28.5968, 3.5114, 38.00582),
    2: (24.9218, 8.282, 21.0223, 10.7612, 4.7114, 59.50413),
    3: (44.0987, 9.282, 9.0376, 3.8044, 5.0392, 66.51674),
    4: (50.5007, 12.4744, 1.75, 1.1, 4.6703, 69.64586),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (4.4783, 8.9796e-07, -1.2039e-09, 1.9784e-12, -1.2591e-15),
    21: (-0.1199, -4.7171e-06, -2.8719e-09, -9.2403e-13, -9.8488e-15),
}  # fmt: skip


def rows(d6, d11, d14, d20, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (156.9863, 1.5, 1.84666),  # 1
        (81.6688, 1.0, None),
        (79.9629, 10.95, 1.603),
        (-557.6591, 0.1, None),
        (71.5456, 5.95, 1.6968),  # 5
        (171.379, d6, None),
        (392.9948, 1.2, 1.7945),
        (30.9447, 7.1, None),
        (-1455.4522, 0.9, 1.835),
        (49.2595, 4.4, 1.84666),  # 10
        (0.0, d11, None),
        (-48.0862, 1.0, 1.63854),
        (44.6394, 3.5, 1.84666),
        (155.2173, d14, None),
        (0.0, 0.7, None),  # 15
        (60.8264, 4.5, 1.49782),
        (-272.3116, 0.1, None),
        (65.4497, 7.15, 1.49782),
        (-55.1048, 1.0, 1.835),
        (-1055.9683, d20, None),  # 20
        (71.2343, 3.55, 1.6968),
        (-210.7443, 9.1, None),
        (81.1307, 9.0, 1.49782),
        (-38.8014, 0.1, None),
        (-173.2366, 1.0, 1.71736),  # 25
        (30.4812, 5.9, None),
        (104.6971, 4.1, 1.7552),
        (-91.7624, d28, None),
        (-37.8613, 1.0, 1.835),
        (-59.9719, d30, None),  # 30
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
