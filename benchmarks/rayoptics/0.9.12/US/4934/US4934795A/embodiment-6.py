"""Zoom lens, 11 elements, 9.24 to 52.49 mm, f/1.43 to 1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d12, d21
    1: (1.3, 18.148, 9.508, 4.378651),
    2: (13.813, 13.373, 1.771, 4.33177),
    3: (19.191, 1.05, 8.715, 4.363696),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.3254, -4.431e-05, -1.143e-06, 1.39e-08, 0.0),
    16: (-0.0667, -5.555e-05, 1.49e-06, -8.421e-09, 5.381e-11),
}  # fmt: skip


def rows(d5, d10, d12, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (75.4264, 0.9, 1.805),  # 1
        (30.0901, 7.22, 1.516),
        (-118.456, 0.1, None),
        (25.8903, 4.857, 1.691),
        (121.226, d5, None),  # 5
        (104.007, 0.9, 1.72),
        (10.3313, 2.982, None),
        (-14.0556, 0.6, 1.728),
        (13.6679, 2.377, 1.847),
        (-947.418, d10, None),  # 10
        (72.7809, 3.0, 1.697),
        (-43.6968, d12, None),
        (0.0, 8.426, None),
        (13.9159, 8.8, 1.806),
        (-30.8763, 0.509, None),  # 15
        (-19.3626, 1.0, 1.844),
        (10.1636, 2.484, None),
        (19.0335, 6.1, 1.804),
        (-19.0335, 5.0, None),
        (0.0, 7.5, 1.516),  # 20
        (0.0, d21, None),  # 21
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
