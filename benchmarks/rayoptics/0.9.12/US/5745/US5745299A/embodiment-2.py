"""Zoom lens, 9 elements, 39.1 to 126.2 mm, f/4.8 to 10.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d6, d11, d16
    1: (2.1422, 3.1245, 13.9984, 8.812641),
    2: (13.401, 3.324, 6.21, 32.076201),
    3: (22.85, 3.724, 1.322, 71.369433),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.2259, 2.969e-06, -1.1515e-07, 2.2574e-09, -1.5781e-11),
    11: (-0.44556, 4.7693e-05, 3.4569e-07, -1.5102e-08, 2.3029e-10),
    14: (6.1858, -5.4976e-05, 2.3559e-07, -2.2466e-09, 8.1111e-12),
}  # fmt: skip


def rows(d5, d6, d11, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (22.891, 3.7, 1.84666),  # 1
        (15.8531, 0.23, None),
        (12.934, 0.43, 1.52725),
        (14.2983, 2.76, 1.54814),
        (23.455, d5, None),  # 5
        (0.0, d6, None),
        (-9.23, 1.4, 1.7995),
        (-13.4092, 0.1, None),
        (45.46, 4.63, 1.48749),
        (-9.7289, 0.2, 1.52725),  # 10
        (-11.224, d11, None),
        (-59.749, 3.71, 1.68893),
        (-21.199, 0.2, 1.52725),
        (-33.677, 2.43, None),
        (-13.8729, 1.6, 1.6968),  # 15
        (480.505, d16, None),  # 16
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
