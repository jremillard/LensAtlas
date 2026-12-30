"""Zoom lens, 6 elements, 6.45 to 18.59 mm, f/2.66 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (13.7, 5.6, 1.9),
    2: (6.34, 10.43, 1.6),
    3: (2.1, 18.08, 1.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (4.986, -0.000157553, -2.56359e-06, -2.06881e-07, -1.96672e-09, 0.0),
    4: (0.0, -0.000380671, -3.3562e-07, -7.60214e-07, 2.91748e-08, -6.16124e-10),
    6: (2.683, -0.000748363, -3.47002e-05, -1.28246e-06, 0.0, 0.0),
    7: (5.711, 0.0001876, -3.25799e-05, -5.16557e-08, 0.0, 0.0),
    12: (0.0, 0.000690315, -3.12977e-05, 1.51283e-06, -3.12539e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (268.142, 0.9, 1.83481),  # 1
        (6.466, 2.05, None),
        (23.852, 2.25, 1.84666),
        (-115.636, d4, None),
        (0.0, 0.52, None),  # 5
        (9.836, 2.1, 1.58913),
        (-14.876, 0.1, None),
        (4.7, 2.01, 1.60311),
        (7.84, 0.7, 1.84666),
        (3.321, d10, None),  # 10
        (-234.912, 2.23, 1.52542),
        (-9.384, d12, None),
        (0.0, 0.96, 1.54771),
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.8, None),  # 16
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
