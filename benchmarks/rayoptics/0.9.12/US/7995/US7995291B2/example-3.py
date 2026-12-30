"""Document scanner lens, 6 elements, 31.9 mm, f/4.5, 0.22 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 169.82  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-1.4742, 3.724e-05, -2.226e-05, -3.336e-06, 1.408e-07, 1.505e-08, -5.872e-10, -1.265e-10, 5.953e-12),
    2: (-0.8448, 8.508e-05, -1.993e-05, -2.973e-07, 2.721e-07, -6.425e-09, 2.184e-09, 4.589e-10, -3.891e-11),
    9: (-0.2507, 6.499e-05, -8.047e-05, 4.324e-06, -7.424e-07, -9.456e-10, 2.83e-08, 1.162e-09, -6.86e-10),
    10: (-0.0086, 4.906e-05, -2.943e-05, 1.32e-05, -1.455e-06, -1.642e-07, 2.18e-08, 5.445e-09, -6.412e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.74, 2.07, 1.58364),  # 1
    (8.59, 8.23, None),
    (19.62, 4.55, 1.755),
    (-29.11, 0.96, 1.6668),
    (24.91, 2.17, None),  # 5
    (0.0, 0.82, None),
    (51.37, 2.65, 1.834),
    (-64.73, 1.78, None),
    (-22.02, 3.42, 1.53112),
    (-12.82, 12.32, None),  # 10
    (-13.36, 3.0, 1.80518),
    (-29.59, 17.71789, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
