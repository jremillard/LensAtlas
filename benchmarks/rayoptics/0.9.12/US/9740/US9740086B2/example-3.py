"""Projection zoom lens, 18 elements, 37.25 to 44.72 mm, f/2.39 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14, d17, d21, d29, d35
    1: (12.552, 11.152, 107.537, 17.19, 13.775, 0.8, 22.697),
    2: (12.552, 11.199, 70.206, 30.394, 14.967, 3.784, 42.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.692, 3.46913e-07, -2.09957e-11, -1.69093e-15, -7.73283e-19, 1.90207e-22, -6.26777e-26, 4.99264e-30),
    4: (-0.438, 2.49771e-07, -6.33341e-11, 3.55868e-14, -2.99827e-17, 8.4866e-21, -1.45275e-24, 1.15164e-28),
}  # fmt: skip


def rows(d4, d10, d14, d17, d21, d29, d35):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (297.83, 10.38, 1.51633),  # 1
        (663.962, 0.3, None),
        (108.947, 5.0, 1.53116),
        (73.023, d4, None),
        (92.52, 4.0, 1.84666),  # 5
        (48.907, 26.925, None),
        (-787.282, 3.5, 1.618),
        (83.701, 19.151, None),
        (-90.457, 5.0, 1.437),
        (337.199, d10, None),  # 10
        (-161.908, 4.209, 1.84666),
        (-130.19, 1.0, None),
        (163.938, 18.583, 1.60342),
        (-157.341, d14, None),
        (0.0, 33.165, None),  # 15
        (110.404, 12.371, 1.69895),
        (283.989, d17, None),
        (115.391, 6.84, 1.48749),
        (-622.821, 11.851, None),
        (84.293, 2.0, 1.497),  # 20
        (53.174, d21, None),
        (-62.455, 2.6, 1.90366),
        (452.216, 0.697, None),
        (189.917, 11.698, 1.8061),
        (-87.632, 0.3, None),  # 25
        (1539.784, 12.958, 1.497),
        (-53.178, 2.36, None),
        (-48.798, 2.0, 1.8061),
        (-87.5, d29, None),
        (164.109, 15.195, 1.437),  # 30
        (-68.983, 0.2, None),
        (-87.051, 2.8, 1.8061),
        (94.468, 1.804, None),
        (103.824, 14.163, 1.437),
        (-121.317, d35, None),  # 35
        (218.322, 9.674, 1.80809),
        (-288.927, 10.0, None),
        (0.0, 80.0, 1.5168),
        (0.0, 22.691, None),  # 39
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
print(json.dumps(out))
