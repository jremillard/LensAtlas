"""Zoom lens, 7 elements, 6.8 to 19.6 mm, f/3.9 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.34  # no value depends on it

POSITIONS = {  # d3, d12
    1: (19.25, 1.8),
    2: (5.97, 5.82),
    3: (2.08, 9.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000293453, -2.64599e-06, -2.24119e-08, 2.97856e-10),
    3: (0.0, 0.000113735, 4.24332e-06, -2.79169e-07, 2.92069e-09),
    5: (0.0, 9.14199e-05, -0.000131362, 3.90582e-05, -4.1467e-06),
    7: (0.0, 0.00288368, -0.000444459, 0.000192375, -2.13182e-05),
    10: (0.0, 0.00106607, 3.48197e-05, 6.44665e-06, 0.0),
}  # fmt: skip


def rows(d3, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-17.815, 0.5, 1.497),  # 1
        (10.941, 1.15, 1.84666),
        (13.902, d3, None),
        (0.0, -0.04, None),
        (4.551, 1.83, 1.72916),  # 5
        (8.057, 1.2, 1.497),
        (5.646, 0.5, None),
        (7.883, 1.75, 1.72916),
        (1190.884, 1.35, 1.94595),
        (8.753, 4.29, None),  # 10
        (8.0, 2.63, 1.7552),
        (13.916, d12, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.39, None),  # 16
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
print(json.dumps(out))
