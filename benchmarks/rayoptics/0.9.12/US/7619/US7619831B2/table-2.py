"""Zoom projection lens, 12 elements, 15.91 to 30.74 mm, f/2.29 to 3.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d9, d21, d23
    1: (25.95, 34.39, 0.4840118),
    2: (8.77, 46.59, 0.5024717),
    3: (1.08, 57.22, 0.5028838),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-20.089, 4.3326e-05, -9.4823e-08, 5.2426e-10, -1.657e-12, 2.9925e-15),
    16: (3.635, 2.4829e-05, 9.9398e-09, -1.8713e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (51.631, 2.32, 1.8061),  # 1
        (14.917, 5.27, None),
        (-84.6, 5.45, 1.6968),
        (28.003, 9.38, 1.6727),
        (-68.123, 2.2, None),  # 5
        (-15.908, 4.99, 1.7725),
        (-34.907, 0.2, None),
        (674.587, 2.69, 1.6932),
        (-59.759, d9, None),
        (27.392, 5.25, 1.497),  # 10
        (-133.527, 0.2, None),
        (34.43, 3.58, 1.48749),
        (222.552, 5.68, None),
        (-36.244, 1.5, 1.8042),
        (19.263, 5.27, 1.58313),  # 15
        (-169.916, 0.2, None),
        (34.307, 6.41, 1.58913),
        (-28.074, 0.2, None),
        (-225.612, 1.2, 1.8042),
        (18.296, 7.7, 1.48749),  # 20
        (-39.714, d21, None),
        (0.0, 3.0, 1.48745),
        (0.0, d23, None),  # 23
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
