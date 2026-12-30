"""Zoom lens, 6 elements, 5.8 to 22.2 mm, f/2.71 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d12
    1: (12.17, 1.3),
    2: (4.33, 5.48),
    3: (0.49, 13.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000681162, 2.01536e-05, -2.08991e-06, 4.58655e-08),
    6: (-0.456, -1.96453e-05, 1.9611e-05, 2.34309e-07, 0.0),
    10: (0.0, 0.00106482, 3.13255e-05, -2.41829e-06, 2.00493e-07),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-23.483, 0.7, 1.883),  # 1
        (6.256, 1.46, None),
        (12.278, 1.52, 1.84666),
        (-353.569, d4, None),
        (0.0, 0.0, None),  # 5
        (5.791, 2.4, 1.61772),
        (-10.057, 0.5, 2.00069),
        (29.274, 0.25, None),
        (8.54, 2.15, 1.51742),
        (-12.235, 5.99, None),  # 10
        (-3.567, 1.0, 1.618),
        (-6.673, d12, None),
        (0.0, 0.84, 1.53996),
        (0.0, 0.26, None),
        (0.0, 0.49, 1.51633),  # 15
        (0.0, 0.58, None),  # 16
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
