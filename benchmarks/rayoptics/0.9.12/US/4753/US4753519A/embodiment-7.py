"""Projection television lens with liquid cooling, 100 mm F/0.99, embodiment 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 852.4388  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.630076, -2.39607e-07, 5.84274e-11, -2.64553e-14, 4.60514e-19),
    2: (0.0, -2.16803e-08, 6.34962e-11, -2.28945e-14, 8.23373e-19),
    5: (-4.77638, -5.15458e-06, 1.56966e-09, -6.05097e-13, 1.35551e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (97.489, 16.25, 1.494),  # 1
    (-2316.876, 57.1, None),
    (177.545, 14.05, 1.662),
    (-177.545, 61.04, None),
    (-48.311, 3.51, 1.494),  # 5
    (0.0, 4.12, 1.4),
    (0.0, 9.93, 1.507),
    (-2064.209, 0.0, None),  # 8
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
