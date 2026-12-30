"""Zoom projection lens, 11 elements, 16.11 to 19.34 mm, f/1.58 to 1.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d5, d9, d12, d19, d23
    1: (8.74, 10.0, 17.67, 0.67, -0.185437),
    2: (7.11, 0.79, 21.96, 7.2, -0.2632607),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (0.0, 9.4476662e-05, -3.3718444e-05, 1.7265749e-06, -7.9742186e-08, -3.0651678e-09, 9.9463611e-11, 1.0002179e-11, 9.5003936e-14, -3.7425556e-14, -2.9784496e-15, -5.0519018e-17, 1.1148368e-17, 1.0482055e-18, -6.322387e-20),
    13: (0.0, -8.8916749e-06, 0.00020211876, -4.0270038e-06, -8.7660625e-07, -5.3265939e-08, 1.8955312e-10, 1.9909609e-10, 3.9322732e-11, 3.4561543e-12, 2.7767448e-14, -3.6674209e-14, -6.3815813e-15, -3.9620487e-16, 9.2752815e-17),
    14: (0.0, 0.0, 0.00021914439, 0.0, -1.2581507e-06, -2.7649056e-08, 1.8048479e-09, 2.5992753e-10, 1.421355e-11, 4.9198274e-14, -1.2853149e-13, -1.3847118e-14, -7.273653e-16, 3.773831e-17, 1.5878413e-17),
}  # fmt: skip


def rows(d5, d9, d12, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (56.202, 1.8, 1.8061),  # 1
        (21.915, 0.2, 1.52771),
        (18.77, 11.37, None),
        (-82.1, 1.6, 1.60311),
        (43.632, d5, None),  # 5
        (0.0, 2.66, 1.84666),
        (-109.769, 0.83, None),
        (44.807, 4.0, 1.8061),
        (257.259, d9, None),
        (47.963, 4.94, 1.7725),  # 10
        (-80.747, 1.3, 1.84666),
        (-260.09, d12, None),
        (-35.463, 1.5, 1.80348),
        (-91.42, 3.4, None),
        (-20.139, 1.2, 1.84666),  # 15
        (73.277, 5.33, 1.60311),
        (-28.351, 0.2, None),
        (-419.25, 7.45, 1.6516),
        (-21.985, d19, None),
        (60.168, 5.88, 1.713),  # 20
        (-86.518, 7.4, None),
        (0.0, 29.5, 1.5168),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
