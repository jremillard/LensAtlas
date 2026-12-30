"""Zoom lens, 5 elements, 9 to 36 mm, f/2.8 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.45  # no value depends on it

POSITIONS = {  # d4, d5, d11
    1: (33.728, 17.547, 13.326),
    2: (5.801, 10.805, 20.06718),
    3: (3.0, 1.0, 29.87158),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.806e-05, 3.8879e-08, 1.2775e-09),
    11: (0.0, 0.00018757, 1.1268e-05, -1.8129e-07),
}  # fmt: skip


def rows(d4, d5, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (26.2863, 1.5, 1.6968),  # 1
        (8.9305, 3.0, None),
        (10.0907, 2.0, 1.68893),
        (12.549, d4, None),
        (0.0, d5, None),  # 5
        (10.7573, 3.6381, 1.7865),
        (-27.3456, 1.0551, None),
        (-16.8356, 4.2941, 1.7847),
        (39.1256, 2.5515, None),
        (68.3012, 1.5668, 1.804),  # 10
        (128.6527, d11, None),  # 11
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
