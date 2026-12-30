"""Lens with several focus positions, 8 elements, 114.89 to 123.83 mm, f/2.9 to 3.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (21.62, 17.58, 3.29, 59.0),
    2: (21.62, 1.0, 5.54, 73.32),
    3: (4.17, 23.29, 3.29, 59.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -1.1713e-06, 2.3419e-10, 3.0228e-13),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (94.233, 6.49, 1.618),  # 1
        (-864.309, 2.59, None),
        (66.957, 6.67, 1.618),
        (133.151, 2.84, None),
        (-688.979, 1.5, 1.72151),  # 5
        (117.321, d6, None),
        (0.0, 3.84, None),
        (-51.412, 1.57, 1.53172),
        (55.245, 3.99, None),
        (-134.894, 3.38, 1.7725),  # 10
        (-62.571, 0.1, None),
        (66.381, 7.71, 1.5924),
        (-71.537, d13, None),
        (-151.613, 5.44, 1.7725),
        (-44.636, d15, None),  # 15
        (-38.543, 1.77, 1.66672),
        (-2464.682, d17, None),  # 17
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
