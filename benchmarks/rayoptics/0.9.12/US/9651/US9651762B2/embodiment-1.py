"""Zoom lens, 15 elements, 9.76 to 170.79 mm, f/2.88 to 3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.49  # no value depends on it

POSITIONS = {  # d7, d15, d16, d22, d25
    1: (1.34, 57.96, 28.98, 1.45, 2.0),
    2: (49.2, 10.1, 6.18, 9.25, 17.0),
    3: (56.36, 2.95, 6.98, 12.58, 12.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (-4.41539, 5.28563e-05, -1.89109e-07, 7.14574e-10, -2.37488e-12, 2.02031e-15),
    18: (0.0, 4.16282e-06, 1.03936e-08, -1.64141e-10, 0.0, 0.0),
    23: (0.391772, -8.64529e-06, -1.96615e-08, 7.94665e-11, -3.34431e-13, 0.0),
}  # fmt: skip


def rows(d7, d15, d16, d22, d25):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (211.055, 2.5, 1.8061),  # 1
        (72.313, 10.52, 1.497),
        (-2679.33, 0.17, None),
        (89.122, 5.86, 1.497),
        (449.444, 0.17, None),  # 5
        (67.656, 6.68, 1.59522),
        (356.1, d7, None),
        (-2219.128, 1.6, 1.83481),
        (19.484, 6.37, None),
        (-76.813, 1.0, 1.7725),  # 10
        (41.036, 1.53, None),
        (33.696, 2.92, 1.95906),
        (232.204, 1.9, None),
        (-49.384, 1.0, 1.59522),
        (386.409, d15, None),  # 15
        (0.0, d16, None),
        (20.286, 6.72, 1.55332),
        (-77.959, 6.76, None),
        (55.195, 0.8, 1.8061),
        (18.092, 2.19, None),  # 20
        (105.348, 3.0, 1.497),
        (-2334.343, d22, None),
        (24.9, 6.87, 1.55332),
        (-22.828, 0.8, 1.8061),
        (-40.092, d25, None),  # 25
        (3362.929, 0.8, 1.497),
        (19.798, 23.65, None),
        (22.187, 3.31, 1.497),
        (-900.767, 3.0, None),
        (0.0, 3.5, 1.51633),  # 30
        (0.0, 2.02, None),  # 31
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
print(json.dumps(out))
