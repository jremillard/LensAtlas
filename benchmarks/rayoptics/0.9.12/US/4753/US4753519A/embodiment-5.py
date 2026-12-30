"""Projection television lens with liquid cooling, 100 mm F/0.99, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 857.2464  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.525626, -2.24405e-07, 5.74635e-11, -2.46801e-14, 1.51322e-18),
    2: (0.0, -2.9359e-08, 5.7343e-11, -2.077e-14, 1.67919e-18),
    5: (-3.6078, -4.72438e-06, 1.80837e-09, -7.86544e-13, 1.76583e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (90.921, 19.08, 1.494),  # 1
    (-813.559, 63.02, None),
    (139.699, 13.88, 1.591),
    (-187.594, 50.42, None),
    (-44.236, 3.47, 1.494),  # 5
    (0.0, 4.77, 1.4),
    (0.0, 9.8, 1.507),
    (-2038.307, 0.0, None),  # 8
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
