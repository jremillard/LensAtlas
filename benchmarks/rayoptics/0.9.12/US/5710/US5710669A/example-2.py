"""Zoom lens, 14 elements, 18.54 to 34.09 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d6, d11, d17, d25
    1: (16.97, 0.89, 9.65, 38.454417),
    2: (4.86, 6.73, 3.82, 47.874611),
    3: (1.05, 9.64, 0.91, 54.290387),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.332965e-06, 1.547466e-09, -4.27366e-12, 1.013502e-14),
    25: (0.0, 9.911284e-06, 1.760862e-08, -1.216068e-11, 2.611625e-13),
}  # fmt: skip


def rows(d6, d11, d17, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (56.477, 2.2, 1.7725),  # 1
        (19.318, 16.34, None),
        (-56.001, 1.6, 1.804),
        (114.64, 3.12, None),
        (138.086, 2.4, 1.84666),  # 5
        (-182.979, d6, None),
        (126.45, 1.2, 1.84666),
        (27.627, 4.49, 1.48749),
        (-83.229, 0.15, None),
        (34.45, 4.45, 1.6398),  # 10
        (-78.015, d11, None),
        (0.0, 2.91, None),
        (-51.628, 2.04, 1.883),
        (-2050.673, 1.49, None),
        (-46.631, 1.42, 1.72916),  # 15
        (39.508, 3.58, 1.84666),
        (-113.167, d17, None),
        (29.737, 6.88, 1.6968),
        (-41.111, 1.0, 1.7185),
        (-162.08, 0.15, None),  # 20
        (29.823, 1.31, 1.80518),
        (21.504, 3.27, None),
        (80.12, 9.21, 1.618),
        (-19.327, 1.6, 1.80518),
        (-60.421, d25, None),  # 25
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
