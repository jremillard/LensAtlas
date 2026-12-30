"""Wide-angle zoom lens for a reflex camera, 12 elements, 18.62 to 33.89 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d8, d11, d23
    1: (15.02, 8.47, 37.02),
    2: (7.91, 5.13, 44.93),
    3: (1.4, 1.4, 58.82),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 1.1264e-05, 1.3342e-07, -7.5733e-10),
    6: (-1.0, -3.799e-05, 4.9293e-08, -9.7407e-10),
}  # fmt: skip


def rows(d8, d11, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (40.623, 1.5, 1.7725),  # 1
        (14.9, 7.75, None),
        (66.393, 1.5, 1.7725),
        (18.346, 3.58, None),
        (40.464, 2.2, 1.52538),  # 5
        (26.924, 2.36, None),
        (88.278, 3.33, 1.80518),
        (-88.278, d8, None),
        (24.75, 3.81, 1.53172),
        (-24.75, 1.6, 1.834),  # 10
        (-328.301, d11, None),
        (0.0, 1.7, None),
        (45.385, 2.51, 1.54814),
        (-45.385, 0.3, None),
        (38.025, 3.46, 1.51742),  # 15
        (-19.31, 1.5, 1.79952),
        (-2345.73, 8.25, None),
        (134.792, 1.5, 1.84666),
        (24.33, 1.4, None),
        (325.5, 2.98, 1.51633),  # 20
        (-27.773, 0.1, None),
        (-814.439, 2.44, 1.51742),
        (-50.165, d23, None),  # 23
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
