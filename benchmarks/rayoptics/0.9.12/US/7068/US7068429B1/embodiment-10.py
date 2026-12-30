"""Zoom lens, 11 elements, 6.33 to 17.9 mm, f/3.6 to 3.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d18, d21, d25
    1: (1.0, 9.69, 4.58, 1.48, 0.011003),
    2: (8.62, 2.07, 2.24, 3.82, 0.009794),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.3546963, -0.00018134249, 1.4711254e-06, 6.1446559e-07, -5.1167734e-09),
    16: (0.0003611, 0.00026156853, 7.4965288e-06, 2.6789629e-07, 1.0390609e-08),
    22: (0.0686725, -0.00015820284, -1.380844e-05, -1.4693717e-07, 9.5170373e-09),
    23: (-0.4439184, 0.00025826125, -2.268253e-05, 4.5503889e-07, -1.7622664e-08),
}  # fmt: skip


def rows(d8, d13, d18, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (58.4629, 0.85, 1.92286),  # 1
        (17.2696, 2.18, None),
        (0.0, 10.7, 1.83481),
        (0.0, 0.1, None),
        (45.7996, 2.5, 1.72916),  # 5
        (-46.577, 0.1, None),
        (19.3917, 2.43, 1.713),
        (-190.7457, d8, None),
        (-31.3548, 0.6, 1.883),
        (6.828, 1.24, None),  # 10
        (-18.0172, 0.61, 1.5168),
        (6.8686, 1.79, 1.84666),
        (52.3656, d13, None),
        (0.0, 0.5, None),
        (6.1596, 2.0, 1.50842),  # 15
        (-34.2194, 0.3, None),
        (6.5854, 0.6, 1.84666),
        (5.2626, d18, None),
        (8.0016, 0.6, 1.92286),
        (5.0, 2.86, 1.48749),  # 20
        (-16.8251, d21, None),
        (-19.3552, 1.0, 1.56865),
        (453.839, 7.3, None),
        (0.0, 1.0, 1.5168),
        (0.0, d25, None),  # 25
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
