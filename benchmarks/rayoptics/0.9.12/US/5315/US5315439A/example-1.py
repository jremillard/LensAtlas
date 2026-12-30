"""Zoom lens, 10 elements, 28.88 to 77.91 mm, f/3.5 to 8.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d18
    1: (3.84, 10.7, 8.28),
    2: (8.42, 5.03, 26.54),
    3: (12.08, 2.05, 49.56),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 6.3680758e-05, -5.3551756e-08, 1.1152752e-09),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-61.536, 1.5, 1.84666),  # 1
        (-790.451, 0.1, None),
        (88.87, 3.64, 1.7725),
        (-53.33, d4, None),
        (-19.164, 1.35, 1.83481),  # 5
        (11.464, 4.5, 1.80518),
        (-410.506, 2.09, None),
        (18.604, 5.25, 1.48749),
        (-11.019, 2.5, 1.80518),
        (-30.809, 0.32, None),  # 10
        (53.762, 2.88, 1.58913),
        (-17.637, d12, None),
        (-307.85, 3.28, 1.80518),
        (-21.476, 0.1, None),
        (-41.134, 1.3, 1.834),  # 15
        (100.927, 4.08, None),
        (-12.365, 1.4, 1.7725),
        (-269.479, d18, None),  # 18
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
