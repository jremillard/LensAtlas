"""Zoom lens, 11 elements, 5.081 to 15.307 mm, f/2.87 to 3.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d10, d19, d21
    1: (1.0, 18.345, 1.0, 1.056302),
    2: (6.481, 8.179, 3.074, 1.077445),
    3: (15.868, 0.847, 5.883, 1.111235),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (5.1558, 0.000109142, -7.88649e-07, 6.95776e-09, -2.88606e-11),
    12: (0.5678, -0.000272169, -6.04473e-06, 1.3819e-07, -1.47112e-08),
    18: (-109722.6, 0.000720399, 1.32008e-05, 7.50297e-07, -2.83837e-08),
}  # fmt: skip


def rows(d5, d10, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (29.023, 0.8, 1.84666),  # 1
        (22.712, 1.757, 1.497),
        (24.448, 0.141, None),
        (24.399, 3.354, 1.72916),
        (100.352, d5, None),  # 5
        (92.631, 0.8, 1.835),
        (6.089, 4.846, None),
        (-13.244, 0.8, 1.5168),
        (9.018, 3.524, 1.702),
        (-25.662, d10, None),  # 10
        (0.0, 0.1, None),
        (7.653, 1.853, 1.6968),
        (-78.558, 2.72, None),
        (-49.283, 0.8, 1.834),
        (5.245, 1.97, 1.7725),  # 15
        (-6.596, 0.8, 1.7552),
        (2508.659, 6.154, None),
        (33.022, 1.4, 1.64769),
        (-63.392, d19, None),
        (0.0, 1.98, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
