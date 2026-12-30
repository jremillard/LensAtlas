"""Miniature camera lens, 3 elements, 2.09 mm, f/2.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.62938, -0.26995, 0.77484, -16.234, 27.383, -19.257, -0.00039326, 0.0),
    2: (-29.05, -0.55626, -6.4299, 78.363, -237.63, -270.66, -0.0003838, 0.0),
    3: (-29.826, -0.39023, 8.8638, -60.647, 484.68, -1520.6, -0.0003901, 0.0),
    4: (-1.0, 0.26801, 3.0255, -2.9066, 60.23, -114.75, -0.00038731, 0.0),
    5: (-1.0, -1.0073, -2.2003, 12.438, -18.569, -139.1, 15.759, 764.18),
    6: (2.4004, -0.41539, 0.16023, -0.2941, 0.21564, 0.104, -0.42798, 0.22504),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.823, 0.32, 1.544),  # 1
    (-3.466, 0.057, None),
    (-4.099, 0.27, 1.64),
    (3.578, 0.36, None),
    (-27.712, 0.75, 1.544),  # 5
    (2.53, 0.2, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.236, None),  # 8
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
