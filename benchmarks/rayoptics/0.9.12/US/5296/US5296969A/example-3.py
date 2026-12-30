"""Zoom lens, 9 elements, 6.7 to 50.44 mm, f/1.85 to 2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d22
    1: (0.9, 17.768, 5.271, 4.668, 1.169304),
    2: (10.456, 8.212, 3.23, 6.708, 1.16981),
    3: (17.368, 1.3, 8.438, 1.5, 1.170547),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.2184, -0.00029162, -5.7161e-06, 8.6256e-08, -3.76e-09),
    16: (-0.0206, -0.00012176, -1.6451e-06, -1.7066e-07, 8.9866e-09),
}  # fmt: skip


def rows(d5, d10, d15, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (32.2978, 1.0, 1.84666),  # 1
        (20.381, 4.3, 1.56873),
        (803.606, 0.15, None),
        (23.6306, 3.0, 1.60311),
        (123.4602, d5, None),  # 5
        (122.5055, 0.7, 1.7725),
        (7.4413, 2.8, None),
        (-9.9914, 0.7, 1.48749),
        (11.3732, 1.95, 1.84666),
        (81.6603, d10, None),  # 10
        (0.0, 1.3, None),
        (6.3227, 4.305, 1.58913),
        (-46.2743, 0.15, None),
        (12.9763, 0.7, 1.84666),
        (5.6762, d15, None),  # 15
        (10.1815, 2.4, 1.58913),
        (-65.9537, d17, None),
        (0.0, 1.6, 1.51633),
        (0.0, 4.4, 1.54771),
        (0.0, 0.5, None),  # 20
        (0.0, 0.6, 1.48749),
        (0.0, d22, None),  # 22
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
