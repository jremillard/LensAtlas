"""Zoom lens, 19 elements, 72.09 to 194.01 mm, f/2.95 to 2.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d19, d24, d38
    1: (6.01, 4.44, 30.02, 11.24, 40.213983),
    2: (16.11, 10.89, 23.72, 0.97, 40.411243),
    3: (30.1, 20.33, 0.51, 0.76, 41.545386),
}

ASPHERES = {  # surface: K, A4, A6
    38: (0.0, 1.25987e-07, -1.29985e-10),
}  # fmt: skip


def rows(d7, d12, d19, d24, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.5, None),  # 1
        (249.563, 1.69, 1.805181),
        (132.976, 1.01, None),
        (148.933, 8.69, 1.48749),
        (-295.554, 0.1, None),  # 5
        (82.715, 5.71, 1.48749),
        (194.445, d7, None),
        (57.47, 1.92, 1.846659),
        (48.542, 0.84, None),
        (51.827, 8.03, 1.48749),  # 10
        (1277.751, 0.0, None),
        (0.0, d12, None),
        (-488.702, 1.28, 1.804),
        (34.917, 6.02, None),
        (-86.952, 1.31, 1.48749),  # 15
        (37.232, 4.07, 1.846658),
        (346.673, 2.76, None),
        (-65.344, 4.63, 1.729157),
        (-2002.69, d19, None),
        (173.365, 6.9, 1.696797),  # 20
        (-60.742, 0.15, None),
        (-307.995, 4.59, 1.48749),
        (-40.369, 1.45, 1.834),
        (-180.725, d24, None),
        (64.378, 3.18, 1.804),  # 25
        (243.834, 3.0, None),
        (0.0, 0.5, None),
        (37.204, 6.38, 1.51633),
        (-344.455, 1.0, 1.620041),
        (34.342, 5.5, None),  # 30
        (0.0, 38.09, None),
        (126.74, 5.12, 1.517417),
        (-74.764, 12.73, None),
        (-42.8, 1.23, 1.834),
        (-107.397, 0.15, None),  # 35
        (123.796, 3.87, 1.743412),
        (4109.991, 0.9, 1.63555),
        (3846.831, d38, None),  # 38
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
