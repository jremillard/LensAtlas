"""Projection television lens, 100 mm F/1.1, embodiment 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2105.577  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -4.5029e-08, 1.1543e-10, 2.4821e-14, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 5.4954e-07, 1.6749e-10, 4.4094e-14, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 1.0789e-06, 3.1363e-09, -2.5385e-12, 8.8236e-16, 9.4861e-20, 3.124e-23, 4.4883e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (74.2, 12.34, 1.491),  # 1
    (241.9, 18.49, None),
    (119.24, 11.41, 1.62),
    (2150.44, 10.68, None),
    (266.02, 4.82, 1.805),  # 5
    (60.52, 9.94, None),
    (72.35, 19.91, 1.62),
    (-103.88, 43.11, None),
    (-38.22, 3.43, 1.491),
    (0.0, 3.96, None),  # 10
    (0.0, 10.3, 1.536),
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
