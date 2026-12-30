"""Zoom lens, 12 elements, 1 to 30.04 mm, f/1.65 to 3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d20, d25
    1: (0.27, 9.78, 4.21, 2.218146),
    2: (8.21, 1.84, 1.75, 4.681269),
    3: (9.73, 0.32, 4.0, 2.431781),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (2.44598, 0.000869023, 0.00016882, -8.16971e-06, 2.13455e-06),
    23: (-6.46142, -0.000542052, 2.63913e-05, 8.71904e-05, -6.81494e-05),
}  # fmt: skip


def rows(d5, d13, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (22.113, 0.44, 1.84666),  # 1
        (8.814, 1.5, 1.622992),
        (-189.638, 0.05, None),
        (9.019, 0.82, 1.834807),
        (24.538, d5, None),  # 5
        (4.772, 0.2, 1.804),
        (1.53, 1.03, None),
        (-4.66, 0.17, 1.696797),
        (4.385, 0.05, None),
        (3.011, 0.65, 1.84666),  # 10
        (-29.069, 0.14, None),
        (-6.157, 0.17, 1.834),
        (41.871, d13, None),
        (0.0, 0.35, None),
        (9.782, 0.8, 1.583126),  # 15
        (-6.742, 0.05, None),
        (8.908, 0.62, 1.603112),
        (-9.21, 0.15, None),
        (-4.595, 0.2, 1.834807),
        (139.182, d20, None),  # 20
        (4.025, 0.17, 1.805181),
        (2.322, 1.0, 1.583126),
        (-6.391, 1.15, None),
        (0.0, 0.88, 1.51633),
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
