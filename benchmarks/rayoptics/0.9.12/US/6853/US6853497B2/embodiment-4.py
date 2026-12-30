"""Wide-angle zoom lens for a reflex camera, 12 elements, 18.62 to 33.81 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d8, d11, d23
    1: (16.21, 7.69, 37.0),
    2: (8.42, 4.77, 44.82),
    3: (1.4, 1.4, 58.26),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 8.7937e-06, 1.3764e-07, -5.8615e-10),
    6: (-1.0, -3.8471e-05, 6.5361e-08, -8.8873e-10),
}  # fmt: skip


def rows(d8, d11, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (42.8, 1.5, 1.7725),  # 1
        (14.9, 7.49, None),
        (55.963, 1.5, 1.7725),
        (18.556, 3.61, None),
        (41.459, 2.2, 1.52538),  # 5
        (27.768, 3.22, None),
        (92.741, 3.31, 1.80518),
        (-92.741, d8, None),
        (25.758, 3.8, 1.53172),
        (-25.758, 1.6, 1.834),  # 10
        (-379.03, d11, None),
        (0.0, 1.7, None),
        (50.501, 2.45, 1.54814),
        (-50.501, 0.3, None),
        (37.704, 3.48, 1.51742),  # 15
        (-20.16, 1.5, 1.79952),
        (-225.0, 8.11, None),
        (98.268, 1.5, 1.84666),
        (22.534, 1.37, None),
        (197.685, 2.91, 1.48749),  # 20
        (-28.799, 0.1, None),
        (-170.4, 2.35, 1.48749),
        (-42.904, d23, None),  # 23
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
