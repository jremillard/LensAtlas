"""Projection lens, 6 elements, 16.735 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.84  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.2e-06, -4.12e-08, 1.96e-10, -4.64e-13, 4.57e-16),
    2: (-0.36145, -1.48e-05, -1.55e-07, 3.73e-10, -1.6e-12, -1.62e-15),
    11: (0.0, -3.42e-05, -4.3e-08, -3.38e-10, 1.48e-12, -4.86e-15),
    12: (0.374933, -7.41e-06, -3.11e-08, -1.86e-10, 7.99e-13, -2.14e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (137.2502, 2.67918, 1.525279),  # 1
    (13.20725, 27.03838, None),
    (33.97213, 4.225561, 1.834),
    (-187.736, 10.93017, None),
    (0.0, 10.29608, None),  # 5
    (-20.8406, 3.720065, 1.784723),
    (24.97922, 7.16298, 1.618),
    (-58.5681, 0.22863, None),
    (52.27049, 6.060089, 1.772499),
    (-42.2814, 0.670936, None),  # 10
    (-1977.21, 6.877584, 1.525279),
    (-29.4531, 9.91922, None),
    (0.0, 25.75, 1.5168),
    (0.0, 0.1, None),
    (0.0, 0.023972, None),  # 15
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
