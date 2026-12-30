"""Zoom lens, 8 elements, 5.51 to 15.82 mm, f/2.8 to 4.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.28  # no value depends on it

POSITIONS = {  # d3, d7, d8, d14, d16, d21
    1: (1.157, 8.238, 5.647, 2.073, 0.994, 1.107127),
    2: (5.471, 3.924, 3.626, 3.422, 1.664, 1.110413),
    3: (8.096, 1.3, 0.936, 4.464, 3.314, 1.111812),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -0.00058146, -3.5256e-07, -1.11e-06, 9.7216e-09),
    9: (-0.2184, -0.00051506, -2.2707e-06, 2.5686e-07, -1.0482e-08),
    15: (0.0, -0.0002263, 1.7763e-05, -1.5096e-06, 9.3766e-08),
}  # fmt: skip


def rows(d3, d7, d8, d14, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (19.09, 1.2, 1.84666),  # 1
        (14.752, 3.1, 1.60311),
        (-7692.387, d3, None),
        (-76.439, 0.84, 1.7725),
        (4.86, 1.81, None),  # 5
        (18.281, 1.76, 1.80518),
        (0.0, d7, None),
        (0.0, d8, None),
        (7.34, 2.64, 1.58913),
        (-22.121, 0.15, None),  # 10
        (8.024, 1.97, 1.72916),
        (52.493, 0.15, None),
        (14.042, 0.7, 1.84666),
        (4.08, d14, None),
        (10.182, 1.74, 1.58913),  # 15
        (1133.033, d16, None),
        (0.0, 1.2, 1.54771),
        (0.0, 1.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 1.0, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
