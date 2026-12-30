"""Zoom lens, 7 elements, 7.5 to 24 mm, f/2.62 to 4.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.37  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d20
    1: (0.763, 8.905, 5.364, 3.78, 0.999874),
    2: (5.939, 3.728, 3.668, 5.476, 0.999916),
    3: (8.968, 0.7, 0.721, 8.422, 1.000345),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.0003235, -2.3201e-05, -5.4541e-08),
    14: (0.0, -0.0015595, -2.355e-06, -4.028e-06),
}  # fmt: skip


def rows(d4, d8, d9, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (21.9353, 0.8118, 1.84666),  # 1
        (12.7786, 0.6952, None),
        (19.3013, 2.4356, 1.6968),
        (-35.406, d4, None),
        (-24.6054, 0.7986, 1.6968),  # 5
        (5.4442, 0.6944, None),
        (5.8118, 1.1753, 1.84666),
        (9.2278, d8, None),
        (0.0, d9, None),
        (5.5808, 2.7787, 1.6935),  # 10
        (-24.4747, 0.8598, None),
        (46.954, 0.7006, 1.84666),
        (5.5217, 1.1696, None),
        (5.864, 1.6469, 1.6935),
        (12.2989, d15, None),  # 15
        (0.0, 1.2, 1.51633),
        (0.0, 3.3, 1.54771),
        (0.0, 0.375, None),
        (0.0, 0.45, 1.51633),
        (0.0, d20, None),  # 20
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
