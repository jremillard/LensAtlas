"""Projection lens, 9 elements, 20 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (16.490954, 8.08713e-06, -6.18187e-09, 4.02789e-12, -7.20705e-16),
    2: (0.070528, 7.73877e-06, -9.19467e-09, 8.30007e-12, -2.85502e-15),
    17: (-30.0, 8.7363e-06, -2.40649e-08, -1.31285e-11, 2.72775e-14),
    18: (30.0, 1.0444e-05, -1.75524e-08, -1.28337e-11, 2.64017e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (699.24232, 6.41, 1.49091),  # 1
    (412.01572, 0.3, None),
    (80.66004, 2.5, 1.6968),
    (31.67874, 7.54, None),
    (78.7023, 2.5, 1.61293),  # 5
    (52.55744, 1.2, None),
    (62.73434, 2.5, 1.63854),
    (33.61138, 50.0, None),
    (44.45248, 4.0, 1.69894),
    (-312.40651, 0.72, None),  # 10
    (0.0, 27.53, None),
    (-32.78267, 2.5, 1.78472),
    (33.16621, 12.21, 1.6968),
    (-61.8731, 0.3, None),
    (47.63476, 15.0, 1.63854),  # 15
    (-71.98256, 0.3, None),
    (82.98694, 2.79, 1.49091),
    (459.11977, 6.0, None),
    (0.0, 38.0, 1.5168),
    (0.0, 9.147692, None),  # 20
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
