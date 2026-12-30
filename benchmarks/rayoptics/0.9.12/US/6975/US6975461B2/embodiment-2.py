"""Zoom lens, 7 elements, 8 to 38 mm, f/2.8 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.4  # no value depends on it

POSITIONS = {  # d2, d8, d13, d19
    1: (0.61, 26.03, 4.77, 0.798802),
    2: (9.07, 12.62, 10.6, 0.796033),
    3: (12.98, 1.94, 21.49, 0.791103),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -4.0179e-06, -2.9658e-08, 0.0),
    10: (0.0, -0.0003038, -8.3596e-07, -3.1215e-07),
    11: (0.0, 2.8981e-05, 6.5248e-07, -2.9311e-07),
}  # fmt: skip


def rows(d2, d8, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (22.06, 3.5, 1.43875),  # 1
        (-83.806, d2, None),
        (146.618, 0.8, 1.883),
        (8.312, 3.48, None),
        (-17.855, 0.8, 1.7725),  # 5
        (80.497, 0.1, None),
        (19.831, 3.0, 1.69895),
        (-25.165, d8, None),
        (0.0, 0.97, None),
        (7.757, 3.3, 1.497),  # 10
        (-21.931, 0.1, None),
        (11.899, 3.6, 1.92286),
        (5.512, d13, None),
        (16.43, 2.8, 1.58913),
        (0.0, 6.24, None),  # 15
        (0.0, 1.6, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, d19, None),  # 19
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
