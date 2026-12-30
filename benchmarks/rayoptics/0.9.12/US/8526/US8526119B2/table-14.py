"""Zoom lens, 7 elements, 4.2 to 12.19 mm, f/2.87 to 5.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.21  # no value depends on it

POSITIONS = {  # d4, d8, d13, d17
    1: (0.816, 9.133, 3.848, 0.95183),
    2: (3.275, 2.196, 8.326, 0.97992),
    3: (0.716, 0.793, 12.288, 1.00612),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.00113741, 7.61474e-05, 2.51338e-06, -2.2174e-07),
    6: (0.0, -0.00195393, 3.17909e-05, 1.20133e-05, -8.0903e-07),
    9: (0.0, -0.00109968, 5.84662e-05, -1.68925e-05, 3.22528e-06),
    10: (0.0, 0.000972533, 0.000128067, -2.56947e-05, 5.07878e-06),
    14: (0.0, -0.00146002, 9.99789e-05, -8.49354e-06, 2.84345e-07),
}  # fmt: skip


def rows(d4, d8, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (41.616, 0.55, 1.83481),  # 1
        (11.433, 1.36, None),
        (0.0, 7.5, 1.90366),
        (0.0, d4, None),
        (37.224, 0.761, 1.83441),  # 5
        (4.893, 1.155, None),
        (8.317, 1.371, 1.84666),
        (56.394, d8, None),
        (4.411, 1.903, 1.4971),
        (-10.38, 0.1, None),  # 10
        (4.644, 1.8, 1.83481),
        (-6.372, 0.52, 1.90366),
        (2.489, d13, None),
        (26.143, 1.73, 1.4971),
        (-7.115, 0.78, None),  # 15
        (0.0, 0.8, 1.5168),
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
