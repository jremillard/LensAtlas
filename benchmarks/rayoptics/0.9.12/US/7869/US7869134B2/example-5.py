"""Zoom lens, 4 elements, 4.5 to 8.5 mm, f/4.0 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

POSITIONS = {  # d2, d7
    1: (3.002, 1.042),
    2: (1.579, 2.34),
    3: (0.85, 3.655),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0029, -0.00262, 0.000973, -0.000113),
    2: (0.0, 0.00332, -0.00519, 0.00273, -0.000444),
    4: (0.0, -0.0117, -0.0015, -0.00502, 0.000786),
    5: (0.0, 0.0291, -0.027, 0.0124, -0.00584),
    6: (0.0, -0.00281, -0.0597, 0.0434, -0.0252),
    7: (0.0, -0.0156, -0.0318, 0.0232, -0.00857),
    8: (0.0, -0.00553, 0.00304, -0.000292, 1.12e-05),
    9: (-0.3, -0.00327, 0.000461, 0.000192, -1.38e-05),
}  # fmt: skip


def rows(d2, d7):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-5.521, 0.8, 1.53048),  # 1
        (12.056, d2, None),
        (0.0, 0.0, None),
        (2.239, 1.576, 1.58913),
        (-2.88, 0.63, None),  # 5
        (-19.734, 0.8, 1.80518),
        (2.053, d7, None),
        (125.784, 1.655, 1.5834),
        (-4.91, 0.8, None),
        (0.0, 0.3, 1.5168),  # 10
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
