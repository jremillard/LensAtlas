"""Projection television lens, 100 mm F/1.05, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2090.958  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -7.4684e-07, -6.7704e-11, -1.5611e-14, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 3.2623e-07, 1.3869e-11, -4.3753e-14, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -7.2608e-07, 3.3164e-09, -2.4835e-12, 8.6127e-16, 8.8523e-20, 3.0302e-23, 4.3724e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (111.76, 18.07, 1.491),  # 1
    (1403.64, 13.37, None),
    (151.86, 10.31, 1.491),
    (0.0, 10.12, None),
    (193.09, 4.6, 1.805),  # 5
    (73.66, 7.67, None),
    (83.74, 22.69, 1.62),
    (-94.33, 43.36, None),
    (-39.85, 3.48, 1.491),
    (0.0, 8.8, None),  # 10
    (0.0, 10.31, 1.536),
    (0.0, 0.0, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
