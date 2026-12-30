"""Zoom lens, 7 elements, 6.35 to 20.92 mm, f/2.8 to 5.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (19.498, 4.871, 2.605),
    2: (5.889, 12.082, 2.37),
    3: (1.22, 19.182, 2.572),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.52632e-05, -4.47801e-06, 1.14446e-08, 4.94698e-09),
    4: (0.0, -0.000140723, -5.68029e-06, 4.18709e-08, 3.68421e-09),
    11: (0.0, -0.00655553, -3.85862e-05, -1.34483e-05, 3.43626e-06),
    12: (0.0, -0.00372742, 0.00010061, 8.6567e-06, 1.80242e-06),
    13: (0.0, 0.000430598, -0.000167363, 1.2565e-05, -3.06367e-07),
    14: (0.0, 0.00102706, -0.000193241, 1.36615e-05, -3.19208e-07),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.6, 1.62041),  # 1
        (7.4389, 2.589, None),
        (16.0265, 1.7, 1.583),
        (48.5052, d4, None),
        (0.0, 0.1, None),  # 5
        (11.9229, 1.0, 1.84666),
        (12.2152, 0.1, None),
        (5.9316, 3.068, 1.835),
        (-6.4249, 1.196, 1.72825),
        (6.365, 0.644, None),  # 10
        (24.5917, 0.88, 1.5247),
        (18.5252, d12, None),
        (63.7441, 1.65, 1.5247),
        (-10.4807, d14, None),
        (0.0, 0.4, 1.45847),  # 15
        (0.0, 1.0, None),
        (0.0, 0.5, 1.56882),
        (0.0, 0.6, None),  # 18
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
