"""Zoom lens, 9 elements, 16.5 to 48.497 mm, f/3.59 to 6.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.83  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (20.918, 4.422, 3.11, 18.149),
    2: (10.249, 6.293, 11.781, 20.549),
    3: (0.762, 8.108, 17.601, 42.921),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.09207e-05, -2.38358e-10, 8.70393e-10, -1.00456e-11),
    4: (0.0, -1.31438e-05, -1.3305e-07, 1.2584e-09, -1.89108e-11),
    7: (0.0, -2.12033e-05, -2.37949e-07, 3.92621e-09, -8.9928e-11),
    8: (0.0, 1.37854e-05, -2.1293e-07, 2.96535e-09, -8.54743e-11),
    15: (0.0, 1.8326e-05, -1.76437e-07, 1.42427e-08, -1.96087e-10),
    16: (0.0, 4.00964e-05, -2.29874e-07, 1.40155e-08, -1.90432e-10),
    18: (0.0, -4.52742e-06, -1.3649e-08, -5.25177e-12, -1.13011e-13),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (31.587, 1.65, 1.83481),  # 1
        (11.323, 7.748, None),
        (-72.114, 1.18, 1.6935),
        (41.0, 1.819, None),
        (33.871, 4.0, 1.84667),  # 5
        (205.069, d6, None),
        (16.767, 3.8, 1.58913),
        (-102.514, 4.454, None),
        (0.0, 0.8, None),
        (2065.337, 1.5, 1.72),  # 10
        (10.833, 5.2, 1.497),
        (-22.551, 0.8, None),
        (30.982, 3.73, 1.48749),
        (1029.635, d14, None),
        (-104.322, 1.2, 1.76802),  # 15
        (27.665, d16, None),
        (-74.947, 2.23, 1.61881),
        (-27.598, d18, None),
        (0.0, 2.0, 1.5168),
        (0.0, 0.558, None),  # 20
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
print(json.dumps(out))
