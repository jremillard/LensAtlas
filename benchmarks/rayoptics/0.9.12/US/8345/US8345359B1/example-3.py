"""Miniature camera lens, 3 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.094  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (1.4138, 0.08342, 0.06263, -0.31799, 1.02811, -1.31985, 0.70862, 0.0),
    2: (10.7754, 0.33252, -0.73958, 2.43129, -4.51461, 5.63367, -5.04587, 0.0),
    4: (14.1972, -0.23491, -2.34907, 16.64228, -28.04916, -13.52066, -0.91731, 0.0),
    5: (-0.8615, 0.2899, -0.87926, 1.45126, -1.39766, 0.11436, 0.60182, 0.0),
    6: (-13.9079, -0.61484, 0.37471, -0.05753, -0.02883, 0.05163, -0.03074, 0.00475),
    7: (-4.4099, -0.3288, 0.24323, -0.1217, 0.03321, -0.00516, 0.00136, -0.00033),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.795, 0.578, 1.58),  # 1
    (3.51, 0.243, None),
    (0.0, 0.153, None),
    (-3.801, 1.236, 1.56),
    (-0.6, 0.081, None),  # 5
    (2.389, 0.427, 1.6),
    (0.643, 0.609, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.05, None),  # 9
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
