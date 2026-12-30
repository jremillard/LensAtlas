"""Zoom lens, 7 elements, 39.898 to 142.5002 mm, f/5.92 to 13.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d13
    1: (1.6294, 14.2924, 11.2992),
    2: (6.9543, 7.0722, 34.8735),
    3: (16.0671, 0.65, 69.2829),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.4723, 0.0001309, 3.7192e-07, -7.4944e-09, 3.2574e-10),
    10: (4.6917, 9.6941e-05, 5.2325e-08, 1.6179e-08, -2.0236e-10),
    11: (5.5, 5.6189e-05, 9.8677e-07, -5.3246e-09, 4.5028e-11),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (24.0681, 3.15, 1.497),  # 1
        (-61.415, 0.8, 1.79504),
        (-164.91, d3, None),
        (-15.2863, 1.2, 1.834),
        (34.197, 3.9, 1.76182),  # 5
        (-121.8747, 1.0, None),
        (0.0, 0.95, None),
        (23.4343, 2.1, 1.5145),
        (-13.2664, d9, None),
        (-39.0983, 2.2, 1.68893),  # 10
        (-22.2285, 3.7, None),
        (-9.2035, 1.0, 1.755),
        (-44.6504, d13, None),  # 13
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
