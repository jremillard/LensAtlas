"""Zoom lens, 6 elements, 5.8 to 27.3 mm, f/2.8 to 4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d2, d7, d9, d15
    1: (24.369, 7.695, 1.022, 2.480113),
    2: (4.409, 5.806, 17.033, 1.580144),
    3: (0.8, 6.183, 29.983, 1.028772),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00033078, 1.6001e-05, -2.1531e-07, 9.9631e-10),
    2: (0.0, -0.00060713, 9.8174e-06, 2.5688e-07, -5.9297e-09),
    6: (0.0, -0.00091072, 7.7957e-05, -6.5057e-06, 2.9025e-07),
    7: (0.0, -0.00048772, 0.00010174, -8.8218e-06, 3.8477e-07),
    13: (0.0, 0.00039623, 3.4623e-05, -2.9175e-06, 1.1686e-07),
}  # fmt: skip


def rows(d2, d7, d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-22.07, 1.2, 1.4931),  # 1
        (9.494, d2, None),
        (8.798, 2.582, 1.7665),
        (-31.132, 1.0, None),
        (0.0, 1.0, None),  # 5
        (-21.422, 0.8, 1.84666),
        (17.214, d7, None),
        (25.22, 2.306, 1.78148),
        (-26.647, d9, None),
        (11.922, 0.8, 1.77945),  # 10
        (5.629, 0.436, None),
        (5.762, 3.569, 1.5251),
        (148.618, 1.0, None),
        (0.0, 2.0, 1.5168),
        (0.0, d15, None),  # 15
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
