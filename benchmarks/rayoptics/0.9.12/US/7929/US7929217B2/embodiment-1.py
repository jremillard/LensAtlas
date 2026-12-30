"""Projection lens, five elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.320546, 0.000538, 1.3e-06, 7.85e-07, -2.12e-08, 4.55e-10),
    2: (-0.25643, 4.54e-05, 1.75e-05, -2.14e-07, 1.35e-07, -4.38e-09),
    3: (-0.19766, -0.00041, -1.4e-05, 3.87e-06, -1.43e-07, 4.25e-09),
    4: (1.155419, 1.6e-05, -0.0001, 2.43e-05, 5.66e-07, -2.11e-07),
    9: (-0.63995, -0.00024, 3.92e-06, -3.03e-08, -1.22e-10, 1.59e-12),
    10: (-0.87795, 0.000221, -1.12e-06, 3.39e-08, 2.82e-10, -1.04e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.845876, 0.831851, 1.531),  # 1
    (4.868682, 1.196053, None),
    (4.968513, 3.004715, 1.607),
    (5.91039, 1.013895, None),
    (0.0, 2.389371, None),  # 5
    (-3.97193, 0.8, 1.847),
    (23.51483, 2.958428, 1.883),
    (-7.16358, 0.2, None),
    (12.9186, 4.605687, 1.531),
    (-7.29386, 2.0, None),  # 10
    (0.0, 9.0, 1.569),
    (0.0, 2.0, None),
    (0.0, 0.65, 1.507),
    (0.0, 0.215649, None),  # 14
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
out["image"] = focus(lens)
radius, thickness, index = ROWS[8]
out["f5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
