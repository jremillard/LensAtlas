"""Zoom lens, 10 elements, 30.801 to 78.504 mm, f/4.1 to 10.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (12.0097, 3.99025),
    2: (5.2988, 22.057198),
    3: (1.3903, 48.882258),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -3.123e-06, 7.469e-08, -5.197e-10, 9.731e-13),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (22.7, 3.3, 1.6172),  # 1
        (41.685, 2.6, None),
        (-31.923, 2.0, 1.84042),
        (12.161, 8.6, 1.58144),
        (-41.581, 0.6, None),  # 5
        (27.721, 2.4, 1.65844),
        (0.0, 0.5, None),
        (0.0, 3.6, 1.54739),
        (-11.053, 1.7, 1.86074),
        (-17.203, 2.46, None),  # 10
        (0.0, 1.2, 1.75692),
        (-99.156, d12, None),
        (-20.2, 3.3, 1.80218),
        (-13.351, 2.5, None),
        (-12.371, 1.2, 1.78797),  # 15
        (-26.547, 3.1, None),
        (-13.814, 1.3, 1.62041),
        (-56.3, d18, None),  # 18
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
