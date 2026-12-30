"""Zoom lens, 6 elements, 6.38 to 18.19 mm, f/2.85 to 5.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (15.34, 9.26, 0.37, 0.494888),
    2: (6.92, 10.54, 2.82, 0.498727),
    3: (1.85, 12.81, 6.5, 0.515862),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000217189, -2.98032e-05, 1.48353e-06, -3.40461e-08, 3.02907e-10),
    2: (0.0, -0.000207586, -4.33996e-05, 5.25203e-07, 3.32246e-08, -1.94333e-09),
    5: (0.0, -0.000528573, -1.33398e-05, 2.7591e-07, 0.0, 0.0),
    6: (0.0, 0.000855888, -1.76624e-05, 6.79592e-07, 0.0, 0.0),
    11: (0.0, -0.00332411, -0.000352006, 4.66226e-05, -2.64394e-06, 3.32286e-08),
    12: (0.0, -0.00356302, -0.000147838, 2.30901e-05, -1.23575e-06, 1.93601e-08),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (50.191, 0.72, 1.8061),  # 1
        (5.444, 2.89, None),
        (10.422, 1.27, 1.94595),
        (16.946, d4, None),
        (7.04, 1.81, 1.5254),  # 5
        (-8.786, 1.69, None),
        (-16.277, 0.62, 2.0033),
        (14.256, 1.22, None),
        (-148.022, 1.28, 1.51742),
        (-5.866, d10, None),  # 10
        (-36.746, 1.12, 1.5247),
        (42.022, d12, None),
        (0.0, 0.64, 1.54892),
        (0.0, 0.64, None),
        (0.0, 0.64, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
