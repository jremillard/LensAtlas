"""Zoom lens, 6 elements, 6.6 to 24.2 mm, f/2.9 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (24.63, 6.73, 0.01646),
    2: (11.07, 14.48, 0.01928),
    3: (3.81, 29.71, 0.021943),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-2.5601, 1.7943e-05, 0.00054813, -0.00010746, -3.861e-06, 3.1247e-06, -3.377e-07, 1.3013e-08, -9.1717e-11),
    2: (-1.22093, -4.2011e-05, 0.00092119, -0.00014507, -2.6578e-06, 2.5815e-06, -1.4281e-09, -3.3589e-08, 1.9861e-09),
    9: (-4.4652, 0.0, 0.0007803, 0.0, -1.9405e-05, 0.0, 1.4712e-07, 0.0, -1.1524e-08),
    10: (-1.43809, 0.0, 0.00049575, 0.0, 5.5959e-06, 0.0, -4.3438e-08, 0.0, -8.4156e-09),
    11: (0.0244, -0.00050064, 0.00013167, -5.7707e-05, 8.2414e-06, 7.1311e-08, -4.1044e-08, -7.4509e-10, 1.3686e-09),
    12: (0.4509, -0.00015774, 0.00010006, 2.4604e-06, -3.5696e-07, -2.32e-07, 1.2663e-07, 3.3138e-10, -2.8194e-10),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (5105.97, 1.63, 1.80348),  # 1
        (7.2341, 3.8, None),
        (13.0616, 3.11, 1.92286),
        (23.7108, d4, None),
        (0.0, 0.58, None),  # 5
        (8.4581, 5.67, 1.713),
        (-35.2321, 1.02, 1.84666),
        (8.8613, 0.155, None),
        (8.2876, 3.88, 1.68893),
        (37.6498, d10, None),  # 10
        (-99.2157, 2.32, 1.5168),
        (-14.273, 6.01, None),
        (0.0, 1.0, 1.5168),
        (0.0, d14, None),  # 14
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
