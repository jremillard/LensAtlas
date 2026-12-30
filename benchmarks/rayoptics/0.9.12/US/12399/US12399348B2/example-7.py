"""Miniature camera lens, 5 elements, 2.02 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-39.9156, -0.58978, 7.0649, -119.05, 1197.4, -7743.2, 31914.0, -79937.0, 109970.0, -63524.0),
    3: (93.921, 0.070895, -4.4775, -91.856, 944.16, -4181.8, 10890.0, -17168.0, 15014.0, -5543.1),
    4: (-99.0022, 1.3333, -6.1182, -66.335, 578.12, -1951.6, 3621.8, -3912.4, 2318.8, -584.76),
    5: (3.6238, 0.91592, 2.2162, -32.969, 144.96, -368.74, 582.2, -557.16, 294.36, -65.528),
    6: (-1.3973, -0.30573, 0.019898, -5.6401, 34.206, -89.544, 124.82, -96.622, 39.434, -6.6662),
    7: (-3.9401, -0.11511, 0.3684, -5.1326, 21.454, -45.541, 55.767, -40.103, 15.844, -2.6704),
    8: (1.5974, 0.40875, 0.54593, -1.9558, 0.71719, 5.332, -10.729, 9.2828, -3.9431, 0.67156),
    9: (-2.7504, -0.20127, 0.38874, -0.93632, 1.8899, -2.099, 0.89824, 0.34943, -0.4541, 0.11534),
    10: (-0.5753, -0.74893, 1.4759, -3.4879, 5.758, -6.2984, 4.4165, -1.8961, 0.45111, -0.045324),
    11: (-3.859, -0.077496, -0.099233, 0.22714, -0.24454, 0.15683, -0.061838, 0.014651, -0.0019162, 0.00010652),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.18, None),  # 1
    (6.2242, 0.3453, 1.55),
    (8.9564, 0.026, None),
    (18.5694, 0.2763, 1.55),
    (-2.3866, 0.025, None),  # 5
    (1.214, 0.21, 1.68),
    (1.0954, 0.2718, None),
    (-1.9105, 0.85, 1.55),
    (-0.6607, 0.022, None),
    (1.0956, 0.3463, 1.68),  # 10
    (0.5308, 0.5623, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3282, None),  # 13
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
