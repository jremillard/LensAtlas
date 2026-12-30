"""Zoom lens, 13 elements, 9.47 to 90.38 mm, f/2.88 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.47  # no value depends on it

POSITIONS = {  # d5, d11, d21, d23
    1: (0.87, 19.84, 4.54, 3.71),
    2: (19.89, 5.6, 10.71, 13.97),
    3: (33.37, 0.34, 11.13, 20.74),
}

ASPHERES = {  # surface: K, A4
    12: (-0.845227, 1.3944e-05),
    13: (-8685.05, 4.10606e-06),
    19: (-3.85528, 4.55958e-05),
}  # fmt: skip


def rows(d5, d11, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (57.391, 1.38, 1.90366),  # 1
        (34.868, 4.72, 1.497),
        (338.436, 0.17, None),
        (38.971, 3.96, 1.59522),
        (346.082, d5, None),  # 5
        (5606.902, 0.79, 1.83481),
        (9.859, 4.71, None),
        (-25.716, 0.6, 1.59522),
        (27.539, 0.17, None),
        (18.412, 1.8, 1.95906),  # 10
        (52.663, d11, None),
        (12.985, 1.96, 1.76802),
        (-555.243, 0.43, None),
        (8.824, 2.16, 1.497),
        (39.535, 0.75, 1.69895),  # 15
        (7.0, 3.37, None),
        (0.0, 0.0, None),
        (0.0, 5.5, None),
        (19.968, 2.56, 1.58313),
        (-13.966, 0.6, 2.001),  # 20
        (-24.109, d21, None),
        (-25.072, 0.6, 1.497),
        (152.545, d23, None),
        (16.123, 3.54, 1.497),
        (120.207, 2.64, None),  # 25
        (0.0, 2.93, 1.51633),
        (0.0, 1.0, None),  # 27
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
print(json.dumps(out))
