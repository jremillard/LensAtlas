"""Projection television lens with plastic aspheres, 13.1 mm F/3, embodiment 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.66  # no value depends on it
DISTANCE = 635.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (83.51789, 2.996011e-05, -5.60335e-08, 8.894339e-11, -5.843887e-14, -3.640388e-18, 3.114481e-20),
    2: (-31.94053, 2.445142e-05, -6.103844e-08, 1.027784e-10, -7.754485e-14, 7.95714e-18, 1.208113e-20),
    17: (-31.27388, 1.877552e-05, -1.893499e-07, -3.406045e-10, 7.957195e-13, -3.597344e-15, 1.302733e-17),
    18: (-0.1752637, 4.354253e-05, -1.080345e-07, -3.745958e-10, 1.359597e-12, -8.899236e-16, -2.429771e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-841.9209, 3.203478, 1.489992),  # 1
    (-5231.554, 1.095062, None),
    (69.51901, 2.734992, 1.835),
    (20.32793, 11.6905, None),
    (-43.21449, 12.99298, 1.740779),  # 5
    (-65.22959, 0.2498337, None),
    (53.61654, 1.500052, 1.72),
    (32.30624, 14.56074, None),
    (37.5226, 12.9999, 1.76182),
    (-331.5616, 14.39014, None),  # 10
    (0.0, 10.73627, None),
    (-21.70731, 1.514359, 1.7552),
    (19.60065, 4.571194, 1.757),
    (-52.34443, 2.161839, None),
    (28.50746, 12.52248, 1.691),  # 15
    (-45.47605, 1.647272, None),
    (67.77147, 1.494541, 1.489992),
    (387.8449, 5.0, None),
    (0.0, 26.0, 1.5168),
    (0.0, 3.0, None),  # 20
    (0.0, 2.74, 1.471693),
    (0.0, 1.600438, None),  # 22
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
