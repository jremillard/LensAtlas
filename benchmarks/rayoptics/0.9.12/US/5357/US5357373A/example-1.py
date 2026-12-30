"""Projection lens for a television tube, 73.2 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 648.748  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.39128e-06, -7.04233e-10, -2.34039e-13, 1.54546e-16),
    2: (0.0, -9.75282e-07, -7.28753e-10, 1.3477e-12, -4.32777e-16),
    3: (0.0, 9.76069e-06, -4.95042e-09, 2.22734e-12, -5.94013e-16),
    4: (0.0, 1.00671e-05, -5.51495e-09, 1.30134e-12, -1.38681e-16),
    7: (0.0, -1.19785e-06, 9.3358e-10, -1.864e-12, 9.10699e-16),
    8: (0.0, -2.92322e-07, 8.13352e-10, -1.54755e-12, 8.40542e-16),
    9: (0.0, -2.15669e-06, 2.82314e-10, 6.99156e-13, -4.02743e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (65.0935, 7.643, 1.49193),  # 1
    (180.4744, 10.102, None),
    (-53.8844, 3.5, 1.49193),
    (-74.8391, 4.866, None),
    (72.816, 21.5, 1.5168),  # 5
    (-120.5622, 15.62, None),
    (-403.5096, 7.8, 1.49133),
    (-87.0411, 29.001, None),
    (-41.9562, 3.2, 1.4908),
    (-45.0, 8.0, 1.43828),  # 10
    (0.0, 14.1, 1.55206),  # 11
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
out["bf"] = focus(lens)
print(json.dumps(out))
