"""Zoom lens, 5 elements, 4.3 to 12.2 mm, f/3 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.21  # no value depends on it

POSITIONS = {  # d3, d7, d9
    1: (8.314, 1.4, 2.525),
    2: (3.2, 6.705, 1.596),
    3: (1.4, 9.84, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00123, -4.9e-05, 2.2e-06, -4.13e-08),
    3: (0.0, 0.0002, -4.12e-05, 4.99e-06, -1.92e-07),
    5: (0.0, -0.000817, -0.00037, 0.000212, -6.7e-05),
    7: (0.0, 0.0104, 0.000921, 0.000527, -0.00011),
    8: (0.0, 0.00106, -0.000134, 1.23e-05, -9.04e-08),
    9: (0.0, 0.00605, -0.000384, 2.29e-05, -2.4e-08),
}  # fmt: skip


def rows(d3, d7, d9):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-9.056, 0.8, 1.53048),  # 1
        (6.929, 1.91, 1.5834),
        (28.038, d3, None),
        (0.0, 0.1, None),
        (3.171, 1.342, 1.85335),  # 5
        (-6.828, 1.183, 1.72284),
        (2.898, d7, None),
        (45.88, 1.926, 1.53048),
        (-4.449, d9, None),
        (0.0, 0.5, 1.5168),  # 10
        (0.0, 0.5, None),  # 11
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
