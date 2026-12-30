"""Zoom lens, 6 elements, 36.2 to 101.52 mm, f/4.1 to 8.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d8, d12
    1: (1.0, 8.26, 16.62, 6.765423),
    2: (1.17, 8.09, 7.1, 32.439097),
    3: (1.85, 7.41, 2.53, 67.008635),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.19556e-05, -2.69123e-07, -1.14486e-09, -1.06748e-11),
    7: (0.0, 1.21244e-05, 3.43521e-08, 0.0, 0.0),
    10: (0.0, -3.33544e-05, -5.37753e-08, -4.17385e-10, -6.26109e-13),
}  # fmt: skip


def rows(d2, d4, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (50.0, 1.5, 1.713),  # 1
        (46.14, d2, None),
        (24.306, 1.5, 1.834),
        (19.736, d4, None),
        (110.499, 5.0, 1.51633),  # 5
        (-9.591, 1.5, 1.85026),
        (-12.403, 1.0, None),
        (0.0, d8, None),
        (-66.429, 3.5, 1.56732),
        (-25.943, 4.69, None),  # 10
        (-13.927, 1.7, 1.6968),
        (258.899, d12, None),  # 12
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
