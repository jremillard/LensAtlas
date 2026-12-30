"""Zoom lens for a video camera, 11 elements, 3.31 to 36.94 mm, f/1.86 to 2.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.17  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d23
    1: (0.338, 17.663, 6.906, 0.105, 3.719633),
    2: (10.838, 7.163, 0.981, 6.029, 3.656179),
    3: (15.338, 2.663, 4.479, 2.531, 3.122655),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-4.7799032, 3.007304e-05, -2.7391342e-07, 5.8599429e-09, 3.1263806e-13),
}  # fmt: skip


def rows(d5, d10, d15, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (34.2901, 0.915, 1.84666),  # 1
        (18.0535, 5.6606, 1.63854),
        (-420.7228, 0.0675, None),
        (19.7702, 2.1199, 1.63854),
        (82.532, d5, None),  # 5
        (112.7805, 0.615, 1.72),
        (5.5515, 2.4975, None),
        (-11.1398, 0.5925, 1.72),
        (6.75, 1.6575, 1.80518),
        (92.0808, d10, None),  # 10
        (0.0, 1.4325, None),
        (17.3786, 3.0, 1.58913),
        (-9.151, 0.3825, None),
        (-7.9637, 1.0125, 1.84666),
        (-13.9909, d15, None),  # 15
        (56.55, 1.7175, 1.62041),
        (-20.8837, d17, None),
        (9.5746, 0.8025, 1.80518),
        (6.3503, 0.6025, None),
        (10.5494, 2.415, 1.51633),  # 20
        (-17.2019, 1.0, None),
        (0.0, 5.0, 1.51633),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
