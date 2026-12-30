"""Projection television lens, 100 mm F/1.05, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2096.17  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -1.6899e-08, 9.066e-11, -1.1696e-14, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 6.1854e-07, 1.0128e-10, 4.4314e-14, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -2.5539e-07, 3.3711e-09, -2.4615e-12, 8.2466e-16, 9.0309e-20, 3.0165e-23, 4.3219e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (88.76, 15.69, 1.491),  # 1
    (223.44, 13.55, None),
    (107.52, 11.01, 1.62),
    (626.9, 11.7, None),
    (219.23, 3.44, 1.805),  # 5
    (68.65, 12.52, None),
    (86.17, 21.33, 1.62),
    (-96.55, 48.09, None),
    (-40.16, 3.44, 1.491),
    (0.0, 4.01, None),  # 10
    (0.0, 10.32, 1.536),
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
