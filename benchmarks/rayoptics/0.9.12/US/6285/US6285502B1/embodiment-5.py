"""Zoom lens, 13 elements, 22.6 to 78 mm, f/4.1 to 5.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d24
    1: (1.845, 10.978, 5.3, 28.95637),
    2: (14.212, 5.009, 1.349, 39.538171),
    3: (19.892, 2.0, 1.0, 43.147052),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -0.0001047, -3.4309e-07, -5.3396e-10, -1.4576e-11, -6.9539e-16),
}  # fmt: skip


def rows(d5, d13, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (108.151, 1.3, 1.8335),  # 1
        (51.344, 6.55, 1.58913),
        (-227.303, 0.1, None),
        (26.595, 4.25, 1.713),
        (50.796, d5, None),  # 5
        (42.937, 1.1, 1.8042),
        (10.592, 4.4, None),
        (-30.198, 0.95, 1.7545),
        (23.104, 0.3, None),
        (18.296, 3.7, 1.75),  # 10
        (-41.997, 0.94, None),
        (-15.369, 1.3, 1.6968),
        (-55.424, d13, None),
        (0.0, 0.5, None),
        (24.823, 3.31, 1.62041),  # 15
        (-28.498, 0.11, None),
        (25.329, 4.71, 1.51742),
        (-12.652, 1.36, 1.80741),
        (134.71, d19, None),
        (40.082, 4.82, 1.51823),  # 20
        (-17.987, 1.47, None),
        (-140.644, 0.1, 1.5179),
        (-57.516, 1.4, 1.805),
        (40.734, d24, None),  # 24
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
