"""Zoom lens, 13 elements, 6.016 to 70.908 mm, f/2.858 to 2.892. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d18, d22, d24
    1: (0.7, 35.55, 10.433, 2.0, 3.919169),
    2: (27.688, 8.562, 4.478, 7.956, 3.91698),
    3: (34.15, 2.1, 8.392, 4.041, 3.917942),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    12: (0.0, -8.99303e-05, 5.69615e-07, -6.03117e-08, 1.892e-09, -4.94814e-11, 9.88839e-13, -9.96777e-15),
    16: (-3.49357, -7.73408e-06, -6.03776e-07, 4.22809e-08, -1.35753e-08, 4.95999e-10, 3.03157e-11, -1.63321e-12),
    22: (0.0, 7.00962e-05, -2.91375e-06, 5.67294e-08, 2.65666e-09, 1.24278e-10, -2.38056e-11, 6.21427e-13),
}  # fmt: skip


def rows(d5, d12, d18, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (75.521, 1.5, 1.84666),  # 1
        (41.189, 7.8, 1.497),
        (-202.582, 0.15, None),
        (34.383, 4.7, 1.7725),
        (82.773, d5, None),  # 5
        (82.773, 0.7, 1.835),
        (7.916, 4.8, None),
        (-29.0, 0.7, 1.6968),
        (-500.0, 0.26, None),
        (34.185, 2.8, 1.84666),  # 10
        (-27.799, 1.25, 1.60602),
        (43.0, d12, None),
        (0.0, 1.7, None),
        (13.466, 1.8, 1.72916),
        (413.357, 4.56, None),  # 15
        (15.37, 1.9, 1.66547),
        (-700.0, 0.7, 1.84666),
        (12.477, d18, None),
        (16.956, 2.45, 1.6968),
        (-16.956, 1.2, 1.835),  # 20
        (100.0, 2.25, 1.5145),
        (-32.044, d22, None),
        (0.0, 2.7, 1.51633),
        (0.0, d24, None),  # 24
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
