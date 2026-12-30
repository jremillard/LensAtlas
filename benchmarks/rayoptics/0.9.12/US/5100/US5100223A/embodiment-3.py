"""Video lens, 9 elements, 5.965 to 35.705 mm, f/1.45 to 1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d12, d15, d17
    1: (1.0, 15.894, 4.401, 2.021, 1.091051),
    2: (10.55, 6.344, 2.049, 4.373, 1.085738),
    3: (13.871, 3.023, 3.703, 2.719, 1.073359),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-28.09, 0.0001195, 3.23e-07, 1.137e-08, -3.443e-10),
    15: (0.395, 6.307e-05, 1.494e-06, -8.021e-08, 1.744e-09),
}  # fmt: skip


def rows(d5, d10, d12, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (40.151, 0.9, 1.80518),  # 1
        (19.849, 4.8, 1.58913),
        (-76.574, 0.2, None),
        (14.954, 2.2, 1.58913),
        (27.879, d5, None),  # 5
        (17.496, 0.7, 1.58913),
        (5.468, 3.2, None),
        (-8.045, 0.7, 1.66672),
        (6.929, 2.4, 1.80518),
        (97.444, d10, None),  # 10
        (12.857, 2.9, 1.59561),
        (-38.011, d12, None),
        (23.16, 0.7, 1.84666),
        (7.75, 3.7, 1.6779),
        (-17.412, d15, None),  # 15
        (0.0, 8.0, None),
        (0.0, d17, None),  # 17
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
