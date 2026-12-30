"""Zoom lens, 5 elements, 6.05 to 17.93 mm, f/2.85 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (15.33, 4.42, 7.9, 0.495421),
    2: (4.75, 3.61, 13.84, 0.499336),
    3: (0.8, 3.25, 20.6, 0.494061),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000254126, 2.06088e-06, -2.24736e-08, 1.58114e-10),
    11: (0.0, 0.000720047, -4.16218e-05, 9.594e-06, -6.33877e-07),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-56.51, 1.5, 1.72874),  # 1
        (5.501, 1.33, None),
        (7.503, 1.9, 1.847),
        (13.0, d4, None),
        (6.857, 2.3, 1.656555),  # 5
        (-19.132, 0.8, None),
        (0.0, 1.2, None),
        (-6.803, 1.0, 1.846659),
        (-370.128, d9, None),
        (10.398, 2.0, 1.583126),  # 10
        (-19.026, d11, None),
        (0.0, 3.0, 1.51633),
        (0.0, d13, None),  # 13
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
