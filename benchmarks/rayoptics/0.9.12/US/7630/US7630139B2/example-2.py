"""Zoom lens, 13 elements, 4.743 to 32.255 mm, f/3.5 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d12, d15, d23, d25, d27
    1: (13.2561, 0.6168, 9.137, 0.7312, 9.331, 0.499172),
    2: (4.471, 12.7093, 5.8296, 2.7585, 7.3037, 0.499043),
    3: (0.9229, 21.087, 1.0, 7.8003, 2.2619, 0.49773),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00010262, -1.0226e-06, 1.0248e-08, -9.6537e-11),
    23: (0.0, 0.00092146, 1.1444e-05, -2.1929e-06, 5.1818e-08),
    24: (0.0, -0.00012146, 2.954e-06, -4.2768e-07, 1.0786e-08),
}  # fmt: skip


def rows(d7, d12, d15, d23, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (349.546, 0.7, 1.82114),  # 1
        (11.047, 3.0, None),
        (0.0, 13.85, 1.90366),
        (0.0, 0.1, None),
        (25.715, 2.0, 1.92286),  # 5
        (-52.076, 0.6, 1.8061),
        (19.218, d7, None),
        (39.746, 0.6, 1.84666),
        (13.291, 2.46, 1.72916),
        (-65.314, 0.1, None),  # 10
        (16.957, 1.95, 1.72916),
        (-181.542, d12, None),
        (-14.476, 0.908, 1.92286),
        (-6.657, 0.6, 1.8042),
        (13.066, d15, None),  # 15
        (0.0, 0.5, None),
        (6.933, 1.82, 1.58144),
        (-94.51, 2.86, None),
        (8.175, 2.8, 1.497),
        (-4.927, 0.6, 1.80518),  # 20
        (58.521, 1.03, None),
        (-7.794, 0.7, 1.607),
        (-118.211, d23, None),
        (75.574, 2.25, 1.53048),
        (-8.393, d25, None),  # 25
        (0.0, 0.5, 1.5168),
        (0.0, d27, None),  # 27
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
