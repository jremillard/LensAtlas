"""Zoom lens, 8 elements, 9.2693 to 26.176 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d10, d23
    1: (0.6, 0.539, 16.482, 0.2472819),
    2: (9.255, 1.153, 7.212, 0.2477558),
    3: (16.289, 0.5, 0.832, 0.2474061),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -0.00011023, -3.3203e-07, -1.7349e-07, 6.7607e-09),
}  # fmt: skip


def rows(d4, d8, d10, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (23.8134, 1.2, 1.84666),  # 1
        (18.9173, 0.57, None),
        (20.3588, 6.3, 1.6968),
        (196.7158, d4, None),
        (37.8635, 0.9, 1.6968),  # 5
        (8.9014, 3.5, None),
        (-18.1128, 1.0, 1.6968),
        (31.0344, d8, None),
        (22.2426, 2.0, 1.84666),
        (-86.4801, d10, None),  # 10
        (0.0, 1.5, None),
        (15.9985, 3.2821, 1.834),
        (-15.0641, 0.31, None),
        (-10.8645, 1.8819, 1.84666),
        (16.4371, 2.244, None),  # 15
        (32.8914, 4.0, 1.7725),
        (-10.6783, 1.0, None),
        (0.0, 12.0, 1.51633),
        (0.0, 0.3, None),
        (0.0, 6.0, 1.54771),  # 20
        (0.0, 2.5, None),
        (0.0, 1.0, 1.51633),
        (0.0, d23, None),  # 23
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
