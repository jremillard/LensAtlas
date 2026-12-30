"""Projection television lens, 100 mm F/1.1, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1498.629  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -9.7142e-07, 1.1886e-10, -1.4065e-14, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 4.9157e-07, -1.7179e-10, -6.6569e-15, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -8.858e-07, 3.0694e-09, -2.2827e-12, 9.0239e-16, 9.2987e-20, 3.054e-23, 4.3749e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-870.4, 17.99, 1.491),  # 1
    (-166.5, 16.8, None),
    (120.93, 15.76, 1.491),
    (-404.75, 12.18, None),
    (223.12, 5.15, 1.805),  # 5
    (75.57, 10.03, None),
    (79.17, 23.16, 1.62),
    (-115.68, 46.2, None),
    (-39.41, 3.48, 1.491),
    (0.0, 9.9, None),  # 10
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
