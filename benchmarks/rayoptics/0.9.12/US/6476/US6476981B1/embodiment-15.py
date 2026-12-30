"""Projection television lens with plastic aspheres, 11.76 mm F/3, embodiment 15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.59  # no value depends on it
DISTANCE = 658.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (47.73011, 3.745201e-05, -9.428939e-08, 1.603991e-10, -9.534442e-14, -1.690193e-17, 6.275441e-20),
    2: (46.64074, 3.551608e-05, -1.21375e-07, 2.432507e-10, -1.82963e-13, -4.737799e-19, 3.942747e-20),
    17: (-86.71127, 1.665085e-05, -2.138813e-07, -5.521734e-10, 3.391058e-12, -7.559908e-15, 1.603144e-17),
    18: (-100.0012, 1.78566e-05, -1.324628e-07, -8.530855e-10, 4.248764e-12, -7.870512e-15, 1.240947e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15247.92, 2.694712, 1.489992),  # 1
    (5848.48, 0.2497689, None),
    (34.74974, 1.504101, 1.834807),
    (18.92363, 9.93905, None),
    (-801.5277, 3.479532, 1.651597),  # 5
    (31.99432, 9.869403, None),
    (282.4274, 13.00055, 1.816),
    (-1313.844, 22.70748, None),
    (29.96767, 1.500667, 1.808095),
    (347.0915, 0.7294937, None),  # 10
    (0.0, 16.36707, None),
    (-26.88375, 1.739384, 1.92286),
    (22.01737, 6.057039, 1.799516),
    (-50.75866, 4.457914, None),
    (40.41164, 5.506336, 1.788),  # 15
    (-50.29862, 0.2504059, None),
    (82.25537, 1.496328, 1.489992),
    (-3550.295, 5.0, None),
    (0.0, 26.0, 1.5168),
    (0.0, 3.0, None),  # 20
    (0.0, 2.74, 1.471693),
    (0.0, 1.579896, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
