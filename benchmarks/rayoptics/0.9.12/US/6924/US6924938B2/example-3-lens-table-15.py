"""Zoom lens, 12 elements, 7.4 to 71.78 mm, f/3.1 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.37  # no value depends on it

POSITIONS = {  # d5, d11, d14, d19, d21, d25
    1: (0.531, 21.53, 12.868, 1.705, 2.407, 5.789044),
    2: (13.684, 8.357, 7.309, 4.922, 2.998, 7.549169),
    3: (20.916, 1.166, 1.0, 18.194, 1.7, 1.945699),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.156, -1.26e-06, -2.07e-09, -1.69e-12, -5.84e-15),
    6: (419.293, 2.65e-05, -2.17e-07, 2.09e-09, -8.52e-12),
    13: (-2.278, 0.000105, -4.57e-07, -2.49e-09, 6.78e-11),
    15: (-0.898, -4.22e-05, 7.83e-08, 2.03e-09, -3.48e-11),
    20: (-0.281, -2.95e-06, 3.03e-08, 5.63e-08, -1.31e-09),
}  # fmt: skip


def rows(d5, d11, d14, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (104.665, 1.2, 1.784),  # 1
        (29.362, 4.45, 1.62),
        (360.264, 0.1, None),
        (25.711, 4.956, 1.62),
        (6466.354, d5, None),  # 5
        (-319.91, 1.0, 1.777),
        (10.529, 3.482, None),
        (-44.997, 0.8, 1.583),
        (10.693, 3.955, 1.75),
        (-13.121, 0.8, 1.773),  # 10
        (44.864, d11, None),
        (0.0, 1.0, None),
        (11.641, 1.3, 1.487),
        (19.475, d14, None),
        (13.988, 2.548, 1.502),  # 15
        (-24.25, 0.1, None),
        (13.903, 3.198, 1.693),
        (-18.843, 3.5, 1.788),
        (7.494, d19, None),
        (14.815, 1.587, 1.487),  # 20
        (967.954, d21, None),
        (0.0, 0.927, 1.549),
        (0.0, 0.8, None),
        (0.0, 0.5, 1.5),
        (0.0, d25, None),  # 25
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
