"""Miniature camera lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.546, -0.0254, 0.0133, -0.071, 0.0854, -0.038),
    3: (0.0, -0.083, 0.0992, -0.113, 0.198, -0.101),
    4: (0.0, -0.0545, 0.0893, -0.0435, 0.0985, -0.0715),
    5: (-14.8, 0.026, -0.12, 0.0244, 0.0779, -0.0472),
    6: (-37.7, 0.0686, -0.15, 0.129, 0.0016, 0.0019),
    7: (12.6, -0.0172, -0.0599, 0.143, -0.103, 0.0323),
    8: (0.0, -0.106, 0.0366, -0.088, 0.284, -0.202),
    9: (0.0, -0.0449, 0.0114, -0.0606, 0.188, -0.0938),
    10: (0.0, 0.184, -0.33, 0.214, -0.0647, 0.00544),
    11: (-4.44, 0.206, -0.288, 0.167, -0.0492, 0.00583),
    12: (-263.0, -0.0738, -0.0381, 0.0299, -0.00606, 0.000404),
    13: (-9.73, -0.0582, 0.012, -0.00222, 0.00021, -6.28e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (1.647, 0.356, 1.544),
    (3.02, 0.104, None),
    (2.721, 0.477, 1.544),
    (-5.437, 0.089, None),  # 5
    (-5.549, 0.205, 1.64),
    (3.552, 0.225, None),
    (15.136, 0.428, 1.64),
    (-5.886, 0.491, None),
    (-2.328, 0.442, 1.64),  # 10
    (-2.275, 0.149, None),
    (8.035, 0.712, 1.534),
    (1.572, 0.174, None),
    (0.0, 0.27, 1.517),
    (0.0, 0.58, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
