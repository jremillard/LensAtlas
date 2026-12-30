"""Zoom lens, 7 elements, 3.75003 to 11.1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.19  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (11.85, 1.12, 0.8910243),
    2: (2.69, 9.04, 0.8949273),
    3: (1.1, 13.12, 0.8929535),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-1.52122, 0.00211152, -1.34125e-05),
    11: (64.9763, 0.000359566, -5.3652e-05),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (60.17, 1.0, 1.7433),  # 1
        (3.472, 2.78, None),
        (8.363, 4.13, 1.84666),
        (17.062, d4, None),
        (0.0, 1.1, None),  # 5
        (6.211, 4.78, 1.6968),
        (-10.395, 0.31, None),
        (-6.817, 2.0, 1.84666),
        (-2163.195, 1.2, None),
        (10.043, 1.6, 1.73077),  # 10
        (21.256, d11, None),
        (154.453, 1.0, 1.804),
        (-23.948, 3.1, None),
        (0.0, 3.1, 1.51633),
        (0.0, d15, None),  # 15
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
