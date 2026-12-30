"""Zoom lens for a digital camera, 8 elements, 5 to 15 mm, f/2.86 to 2.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d15, d17, d19
    1: (12.025, 1.539, 1.867, 1.2036),
    2: (4.233, 7.549, 1.071, 1.2069),
    3: (1.0, 13.23, 0.7, 1.2115),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00045929, -1.6445e-05, 9.7268e-08),
    4: (0.0, 0.00019952, -1.858e-05, 1.3169e-07),
    15: (0.0, 0.0023318, 5.3861e-05, 8.0431e-06),
    16: (0.0, -0.001066612, 1.0988e-05, 7.3776e-07),
    17: (0.0, 5.7518e-05, 2.5791e-06, 7.5725e-07),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (16.568, 0.8, 1.54072),  # 1
        (5.66, 3.185, None),
        (-14.604, 0.8, 1.522),
        (15.524, 0.977, None),
        (15.491, 1.5, 1.84666),  # 5
        (111.102, d6, None),
        (0.0, 0.6, None),
        (12.131, 1.741, 1.7545),
        (584.092, 0.1, None),
        (6.314, 2.408, 1.7545),  # 10
        (24.913, 0.391, None),
        (34.532, 0.8, 1.84666),
        (4.307, 0.932, None),
        (4.479, 2.833, 1.522),
        (9.931, d15, None),  # 15
        (-50.0, 1.8, 1.7545),
        (-9.004, d17, None),
        (0.0, 2.0, 1.5168),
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
