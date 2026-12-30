"""Camera lens, 6 elements, 15 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.75  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.590804, -0.000395356, -1.87359e-05),
    2: (0.902179, -0.000668247, -4.35238e-05),
    3: (0.0786019, 0.000100348, 5.36889e-06),
    4: (90.0, 0.00236995, -5.00552e-05),
    5: (-5.90637, -0.000574098, 0.000124577),
    6: (0.711639, -0.00613172, 0.000201076),
    8: (9.12926, 0.00529083, -0.000833091),
    9: (90.0002, 0.00628003, -0.000733225),
    10: (1.72371, -0.000297948, -2.54947e-06),
    11: (-66.6245, -0.00160347, 0.000106542),
    12: (-3.7109, -0.00138172, 0.000102692),
    13: (1.93714, -0.00341454, 0.00010524),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.009, 1.15, 1.6968),  # 1
    (7.508, 2.75, None),
    (3.702, 1.55, 1.5924),
    (88.71, 0.5, None),
    (7.031, 0.8, 1.80518),  # 5
    (3.311, 0.43, None),
    (0.0, 1.56, None),
    (-9.083, 1.2, 1.64),
    (25.053, 0.59, None),
    (7.503, 1.65, 1.5924),  # 10
    (15.709, 1.37, None),
    (5.989, 1.0, 1.84666),
    (7.775, 3.446505, None),  # 13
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
out["bf"] = focus(lens)
print(json.dumps(out))
