"""Zoom lens, 5 elements, 24.6 to 46.7 mm, f/4.1 to 7.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (6.7, 5.7),
    2: (3.46, 14.7),
    3: (1.1, 27.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.00035559, -1.59678e-05, 5.85032e-07, -4.68799e-08),
    6: (0.0, -4.98895e-05, -1.38253e-05, 6.15923e-07, -4.01522e-08),
    7: (0.0, 0.000207113, 7.66979e-06, -2.49047e-07, 3.08102e-09),
    8: (0.0, 8.23996e-05, 5.53243e-06, -1.43795e-07, 1.51245e-09),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (9.134, 1.5, 1.54814),  # 1
        (11.591, 1.9, None),
        (-13.355, 0.7, 1.80518),
        (-57.507, 2.5, None),
        (19.365, 3.0, 1.58313),  # 5
        (-10.632, d6, None),
        (-36.638, 2.0, 1.497),
        (-37.4, 5.02, None),
        (-7.821, 1.1, 1.72916),
        (-22.153, d10, None),  # 10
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
