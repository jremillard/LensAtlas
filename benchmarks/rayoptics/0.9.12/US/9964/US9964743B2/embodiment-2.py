"""Zoom lens, 13 elements, 4.2 to 11.16 mm, f/1.8 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.21  # no value depends on it

POSITIONS = {  # d7, d14, d15, d21, d24
    1: (0.61, 25.84, 8.14, 8.36, 8.12),
    2: (19.85, 6.61, 3.85, 3.65, 17.12),
    3: (24.66, 1.8, 1.0, 21.58, 2.05),
    4: (11.43, 15.02, 4.05, 7.21, 13.36),
}

ASPHERES = {  # surface: K, A4, A6
    16: (-1.94831, 9.03636e-05, -1.63379e-07),
    20: (0.42017, -0.0001153, -7.75317e-07),
    22: (-1.44647, -6.01637e-07, -2.42151e-07),
}  # fmt: skip


def rows(d7, d14, d15, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (60.176, 1.25, 1.85478),  # 1
        (36.685, 6.31, 1.497),
        (5194.038, 0.15, None),
        (34.537, 4.16, 1.497),
        (145.241, 0.1, None),  # 5
        (27.522, 3.67, 1.59522),
        (58.129, d7, None),
        (56.214, 0.45, 2.04976),
        (6.182, 3.19, None),
        (-23.467, 0.4, 2.001),  # 10
        (38.775, 0.12, None),
        (13.144, 3.45, 1.95906),
        (-10.636, 0.4, 2.001),
        (51.426, d14, None),
        (0.0, d15, None),  # 15
        (12.067, 3.6, 1.6935),
        (-206.102, 4.14, None),
        (36.248, 0.6, 2.001),
        (9.129, 0.77, None),
        (10.27, 2.48, 1.4971),  # 20
        (141.614, d21, None),
        (14.775, 2.96, 1.4971),
        (-19.624, 0.5, 1.94595),
        (-22.712, d24, None),
        (0.0, 1.44, 1.515),  # 25
        (0.0, 3.8, None),  # 26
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
print(json.dumps(out))
