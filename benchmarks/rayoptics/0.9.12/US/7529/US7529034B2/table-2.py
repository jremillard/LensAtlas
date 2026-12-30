"""Zoom projection lens, 13 elements, 15.96 to 30.88 mm, f/2.29 to 3.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d9, d11, d22, d26
    1: (2.86, 27.34, 34.0, 0.508701),
    2: (2.48, 11.62, 43.88, 0.5102441),
    3: (2.1, 0.79, 57.61, 0.4809643),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.32148, 4.31474e-05, -9.97527e-08, 1.24007e-09, -6.98174e-12, 2.29264e-14),
    17: (5.73477, 2.55783e-05, 1.54207e-08, -2.03862e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d11, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (59.524, 2.0, 1.8061),  # 1
        (13.699, 5.6, None),
        (-43.432, 2.8, 1.65844),
        (31.144, 5.3, 1.7552),
        (-39.983, 2.34, None),  # 5
        (-13.283, 1.4, 1.8042),
        (-32.347, 0.2, None),
        (-361.443, 2.3, 1.48749),
        (-40.052, d9, None),
        (-176.501, 4.75, 1.53172),  # 10
        (-38.608, d11, None),
        (24.321, 6.26, 1.497),
        (-56.82, 0.2, None),
        (84.489, 2.98, 1.48749),
        (231.171, 4.14, None),  # 15
        (-30.838, 4.5, 1.8061),
        (-69.969, 4.29, None),
        (-96.792, 6.0, 1.62004),
        (-25.804, 0.2, None),
        (-239.591, 2.25, 1.801),  # 20
        (20.963, 6.99, 1.497),
        (-36.055, d22, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.66, None),
        (0.0, 3.0, 1.48745),  # 25
        (0.0, d26, None),  # 26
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
