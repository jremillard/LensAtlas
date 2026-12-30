"""Projection television lens, 100 mm F/1.05, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2097.016  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -7.1709e-08, -7.9147e-12, 1.0125e-13, -2.1442e-17, 0.0, 0.0, 0.0),
    2: (0.0, 4.0397e-07, 1.4996e-10, 8.1032e-14, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.4829e-06, 3.1587e-09, -1.993e-12, 6.3341e-16, 6.1376e-20, 2.7615e-23, 4.2441e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (108.49, 15.71, 1.491),  # 1
    (243.3, 16.15, None),
    (80.26, 12.4, 1.62),
    (288.7, 8.6, None),
    (219.49, 3.44, 1.805),  # 5
    (68.73, 10.0, None),
    (83.89, 21.36, 1.62),
    (-104.29, 49.32, None),
    (-40.82, 3.44, 1.491),
    (0.0, 6.64, 1.41),  # 10
    (0.0, 10.33, 1.536),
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
