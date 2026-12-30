"""Zoom lens, 6 elements, 6.8 to 19.6 mm, f/4.06 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.34  # no value depends on it

POSITIONS = {  # d3, d10
    1: (20.75, 9.44),
    2: (5.93, 13.5),
    3: (1.59, 16.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000711373, -8.0619e-06, 8.20716e-08, -5.91372e-10),
    2: (1.699, -0.000100477, -3.22516e-06, 1.27304e-08, -6.8492e-10),
    3: (0.0, 0.000452048, 0.0, 0.0, 0.0),
    5: (0.0, -0.00087121, -0.00020352, 3.9875e-05, -3.56969e-06),
    7: (0.0, -0.0043434, -0.0020031, 0.000509009, -8.25084e-05),
    10: (0.0, -0.000499676, 8.47866e-05, -2.01824e-05, 0.0),
}  # fmt: skip


def rows(d3, d10):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-14.031, 0.5, 1.497),  # 1
        (11.216, 1.15, 1.84666),
        (17.084, d3, None),
        (0.0, -0.04, None),
        (4.769, 1.6, 1.72916),  # 5
        (7.779, 1.2, 1.497),
        (2.631, 0.5, None),
        (5.876, 1.75, 1.72916),
        (-7.129, 1.35, 1.94595),
        (-17.837, d10, None),  # 10
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.4, None),  # 14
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
# From surface 10, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[9:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 10, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[9:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 10, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[9:-1])
print(json.dumps(out))
