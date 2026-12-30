"""Zoom lens, 9 elements, 36.5 to 101.999 mm, f/2.92 to 5.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (28.514, 7.253978),
    2: (11.517, 17.18914),
    3: (0.646, 34.94765),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.071674, 3.221728e-07, 4.065251e-09, -1.096925e-11, 1.113897e-14),
    9: (-0.640719, -1.052945e-05, -4.057532e-08, 9.494987e-11, -9.978813e-13),
    15: (-0.241523, -2.499751e-06, 1.21563e-07, -1.683378e-09, 3.317575e-12),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-77.786, 0.945, 1.834),  # 1
        (29.381, 1.237, None),
        (33.157, 3.954, 1.84666),
        (229.379, d4, None),
        (19.893, 5.372, 1.59181),  # 5
        (-46.078, 0.8, 1.835),
        (-211.03, 0.8, None),
        (0.0, 0.8, None),
        (23.248, 3.218, 1.48749),
        (-128.429, 1.178, None),  # 10
        (-60.671, 1.095, 1.834),
        (14.567, 0.101, None),
        (14.697, 8.586, 1.5213),
        (-34.238, 22.249, None),
        (-13.852, 0.791, 1.603),  # 15
        (135.446, 3.44, 1.84666),
        (-77.71, d17, None),  # 17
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
