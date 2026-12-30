"""Zoom lens, 15 elements, 46.103 to 244.329 mm, f/4.505 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d20, d23, d27
    1: (1.813, 23.958, 15.362, 4.953, 22.074274),
    2: (40.834, 6.963, 12.066, 9.043, 19.33153),
    3: (59.661, 2.848, 1.997, 8.692, 46.03699),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -1.2048e-05, 1.1531e-08, 3.8744e-10, -2.2519e-11),
    15: (0.0, 3.4169e-05, 3.9983e-08, -1.1505e-10, -2.1406e-11),
    24: (0.0, 5.4446e-05, -9.1726e-08, -4.0074e-09, -1.2023e-10),
    25: (0.0, 4.3505e-05, 1.5019e-07, -1.1038e-08, -5.5498e-11),
}  # fmt: skip


def rows(d5, d9, d20, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (131.998, 3.414, 1.48749),  # 1
        (-5459.942, 0.2, None),
        (51.155, 1.2, 1.84666),
        (40.467, 5.934, 1.497),
        (248.247, d5, None),  # 5
        (232.973, 0.8, 1.83481),
        (15.545, 2.074, None),
        (17.348, 1.769, 1.84666),
        (30.649, d9, None),
        (0.0, 3.435, None),  # 10
        (-61.6, 0.81, 1.834),
        (19.515, 2.205, 1.84666),
        (93.272, 2.0, None),
        (20.071, 3.637, 1.58313),
        (-116.454, 4.759, None),  # 15
        (139.565, 0.8, 1.90366),
        (19.475, 4.01, 1.497),
        (-32.816, 0.2, None),
        (71.326, 2.941, 1.497),
        (-26.177, d20, None),  # 20
        (119.311, 1.739, 1.84666),
        (-46.36, 0.81, 1.72916),
        (16.944, d23, None),
        (77.813, 1.316, 1.58313),
        (-904.632, 1.763, None),  # 25
        (-30.815, 0.8, 1.72916),
        (-83.899, d27, None),  # 27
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
