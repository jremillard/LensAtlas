"""Miniature camera lens, 4 elements, 3.16 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.0358, -0.04195, 0.0276, -0.2923, -0.001964, 0.68, -1.631, -0.07621),
    3: (0.0, -0.3151, 0.9279, -3.84, 6.899, -6.215, 2.06, 0.0),
    4: (0.0, -0.1069, 1.073, -4.374, 8.096, -7.253, 3.012, 0.0),
    5: (13.74, 0.2013, 0.2598, -0.8222, 1.373, -1.23, 0.7572, 0.0),
    6: (-0.8947, -0.05752, -0.05192, 0.4144, -0.06168, -0.2396, 0.0, 0.0),
    7: (-2.58, -0.2408, 0.1283, -0.0005707, 0.09727, 0.01726, -0.06316, 0.0),
    8: (0.0, 0.02696, -0.1201, 0.07478, -0.05149, 0.0, 0.0, 0.0),
    9: (0.0, -0.04295, -0.0195, -0.000676, -0.002919, 0.0, 0.0, 0.0),
    10: (0.0, -0.237, 0.07941, 0.01147, -0.009529, 0.001205, 0.0, 0.0),
    11: (-6.674, -0.181, 0.09385, -0.03701, 0.01094, -0.001899, 0.0001301, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.16, None),  # 1
    (1.299, 0.558, 1.544),
    (-13.889, 0.02, None),
    (-13.824, 0.251, 1.635),
    (4.239, 0.607, None),  # 5
    (-1.105, 0.378, 1.544),
    (-0.803, 0.02, None),
    (0.0, 0.412, 1.535),
    (0.0, 0.353, None),
    (8.717, 0.221, 1.535),  # 10
    (1.32, 0.22, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.502, None),  # 13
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
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[10:-1])
print(json.dumps(out))
