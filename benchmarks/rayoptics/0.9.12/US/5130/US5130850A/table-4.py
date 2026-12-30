"""Projection television lens, 8 lenses, F/1.19, f = 123.752 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1406.7  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.952598, 8.4008e-08, 5.72336e-11, 1.57689e-14, -6.97782e-18),
    4: (1.597137, 2.70261e-07, 1.02673e-10, 1.57375e-14, -7.20617e-18),
    12: (50.0, -1.27726e-06, -1.77772e-10, -5.52341e-14, 1.75825e-18),
    13: (9.401122, -8.4222e-07, -2.61192e-10, -2.739e-15, -5.69991e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (127.384, 16.723, 1.59162),  # 1
    (1008.508, 1.178, None),
    (143.716, 6.886, 1.49425),
    (168.892, 23.745, None),
    (-660.773, 3.935, 1.62442),  # 5
    (167.559, 23.629, None),
    (99.473, 24.777, 1.59162),
    (-85.814, 3.935, 1.62443),
    (-526.15, 13.681, None),
    (168.08, 16.723, 1.59162),  # 10
    (-640.64, 32.413, None),
    (-1111.572, 8.263, 1.49425),
    (-241.327, 11.0, None),
    (-62.557, 3.675, 1.62443),
    (0.0, 14.1, 1.40196),  # 15
    (0.0, 14.5, 1.5398),
    (-550.0, 0.0, None),  # 17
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
