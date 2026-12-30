"""Zoom lens, 17 elements, 17.55 to 82.51 mm, f/4.1 to 4.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.88  # no value depends on it

POSITIONS = {  # d5, d13, d14, d20, d25, d31
    1: (2.15, 12.92, 4.71, 1.0, 9.25, 38.422021),
    2: (15.83, 5.91, 3.64, 5.37, 4.89, 46.076067),
    3: (30.27, 1.83, 2.35, 8.77, 1.48, 50.249238),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    27: (-0.125893, 9.25532e-06, -3.95378e-10, -2.816e-12, -3.43647e-13),
}  # fmt: skip


def rows(d5, d13, d14, d20, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (110.199, 1.5, 1.84666),  # 1
        (45.988, 7.95, 1.712995),
        (579.052, 0.12, None),
        (44.008, 5.3, 1.772499),
        (122.296, d5, None),  # 5
        (115.056, 1.2, 1.772499),
        (10.499, 5.07, None),
        (-126.527, 1.0, 1.882997),
        (24.408, 0.15, None),
        (16.369, 6.5, 1.761821),  # 10
        (-25.012, 0.11, None),
        (-23.378, 1.0, 1.804),
        (53.261, d13, None),
        (0.0, d14, None),
        (49.724, 0.8, 1.804),  # 15
        (14.06, 3.5, 1.48749),
        (-43.1, 0.15, None),
        (21.634, 4.2, 1.48749),
        (-16.072, 0.9, 1.84666),
        (-19.909, d20, None),  # 20
        (-44.276, 2.0, 1.84666),
        (-16.791, 0.8, 1.72342),
        (108.148, 7.59, None),
        (-17.279, 1.2, 1.48749),
        (-32.589, d25, None),  # 25
        (52.525, 7.5, 1.583126),
        (-21.652, 0.15, None),
        (-73.657, 4.2, 1.48749),
        (-24.96, 0.91, None),
        (-19.074, 1.3, 1.84666),  # 30
        (-40.536, d31, None),  # 31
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
