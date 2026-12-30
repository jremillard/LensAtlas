"""Video lens, 8 elements, 9.28 to 52.5 mm, f/1.9 to 1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d11, d14, d16
    1: (34.665, 3.0, 11.4, 7.0, 7.076441),
    2: (18.01, 19.656, 9.033, 9.367, 7.074359),
    3: (2.0, 35.665, 10.713, 7.687, 7.073799),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 5.986e-05, -6.5476e-08, 3.4805e-08, -9.966e-10, 9.5496e-12),
    10: (0.0, -1.056e-05, -1.0734e-06, 3.1135e-08, -4.3306e-10, 2.214e-12),
}  # fmt: skip


def rows(d4, d8, d11, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (39.683, 1.7, 1.84666),  # 1
        (23.474, 1.4, None),
        (24.829, 6.0, 1.7725),
        (921.795, d4, None),
        (-83.333, 1.0, 1.7725),  # 5
        (10.363, 3.0, None),
        (25.391, 3.5, 1.84666),
        (68.915, d8, None),
        (0.0, 2.1, None),
        (148.259, 3.0, 1.7725),  # 10
        (-35.983, d11, None),
        (48.401, 1.7, 1.84666),
        (14.523, 5.5, 1.713),
        (-25.096, d14, None),
        (0.0, 6.0, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
