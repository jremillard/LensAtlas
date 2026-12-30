"""Zoom lens, 6 elements, 26 to 60 mm, f/4.8 to 8.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d10, d12
    1: (11.6276, 0.2052, 15.2554, 6.396197),
    2: (11.8655, 0.9917, 10.5359, 20.682062),
    3: (3.0, 1.5716, 9.2359, 33.619832),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 5.4728e-06, -6.6174e-08, 1.0863e-09, -6.7513e-12),
    5: (0.0, -0.00010836, -5.116e-07, -2.0619e-08, 2.7576e-10),
    9: (0.0, 3.1244e-05, 7.3573e-09, -1.7945e-09, 5.5525e-11),
    11: (0.0, -1.2192e-05, -1.7153e-06, 6.6287e-08, -6.9675e-10),
}  # fmt: skip


def rows(d2, d6, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-42.8661, 1.3, 1.72916),  # 1
        (-3287.3298, d2, None),
        (44.4545, 2.0, 1.60342),
        (-60.6215, 0.3, None),
        (-25.4522, 1.25, 1.76182),  # 5
        (52.7967, d6, None),
        (10.7441, 1.745, 1.72342),
        (6.5882, 4.403, 1.54072),
        (-13.196, 0.8, None),
        (0.0, d10, None),  # 10
        (-9.3982, 1.4, 1.72916),
        (-44.8312, d12, None),  # 12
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
