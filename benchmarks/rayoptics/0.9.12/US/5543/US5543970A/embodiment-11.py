"""Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.22 to 1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d11, d15, d17
    1: (29.787, 1.4, 5.5, 6.0, 5.0, 8.464394),
    2: (16.964, 14.223, 1.627, 6.3, 8.573, 8.467013),
    3: (2.0, 29.186, 4.72, 6.3, 5.48, 8.467419),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00010808, 1.0462e-08, -1.9798e-08),
    11: (0.0, 3.3515e-05, -1.0359e-08, 1.8918e-10),
    13: (0.0, 7.2402e-05, -3.5959e-08, -1.9113e-09),
}  # fmt: skip


def rows(d4, d8, d9, d11, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (30.747, 1.5, 1.84666),  # 1
        (20.389, 1.4, None),
        (21.788, 5.1, 1.713),
        (2907.315, d4, None),
        (-76.763, 1.2, 1.7725),  # 5
        (8.645, 3.7, None),
        (66.615, 1.9, 1.84666),
        (-104.588, d8, None),
        (0.0, d9, None),
        (19.372, 4.4, 1.7725),  # 10
        (-47.816, d11, None),
        (-32.457, 1.3, 1.84666),
        (16.739, 1.6, None),
        (21.89, 5.0, 1.713),
        (-15.813, d15, None),  # 15
        (0.0, 5.0, 1.5168),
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
