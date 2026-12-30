"""Zoom lens, 7 elements, 5.56 to 21 mm, f/2.99 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (20.48, 4.1, 4.77, 0.498703),
    2: (3.38, 19.88, 3.89, 0.491212),
    3: (2.03, 24.36, 3.61, 0.478492),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.32539, 0.000716011, 5.94492e-06, -1.87944e-07, 4.19999e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (45.108, 1.55, 1.68343),  # 1
        (5.063, 2.92, None),
        (8.903, 1.65, 1.84666),
        (14.057, d4, None),
        (0.0, 0.7, None),  # 5
        (25.157, 1.55, 1.696797),
        (-25.157, 0.1, None),
        (6.523, 3.3, 1.603112),
        (-11.354, 1.25, 1.8061),
        (5.778, 2.02, None),  # 10
        (354.322, 1.25, 1.772499),
        (-15.778, d12, None),
        (17.868, 1.5, 1.48749),
        (-42.556, d14, None),
        (0.0, 0.81, 1.51633),  # 15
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
