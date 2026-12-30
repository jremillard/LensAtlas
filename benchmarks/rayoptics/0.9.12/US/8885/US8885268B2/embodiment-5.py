"""Miniature camera lens, 6 elements, 4.09 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.17906, -0.0016107, 0.012898, -0.0068245, -0.055725, 0.098453, -0.077512, 0.0),
    3: (11.516, -0.11002, 0.031506, -0.00063145, -0.034953, 0.045924, -0.036527, 0.0),
    4: (12.496, -0.077901, 0.070273, 0.090482, -0.12454, 0.048588, 0.015158, 0.0),
    5: (-32.387, -0.0025621, 0.048551, 0.12362, -0.2199, 0.15433, -0.024257, 0.0),
    6: (-13.84, -0.11122, -0.069195, -0.078763, 0.049405, -0.0019139, -1.0945e-07, 0.0),
    7: (-10.39, -0.10872, -0.0794, -0.0071256, -0.015724, -0.0016707, -1.0952e-07, 0.0),
    8: (-40.0, -0.15695, -0.10828, 0.0029347, 0.018161, 0.021053, 0.061853, -0.04847),
    9: (7.2066, -0.079263, -0.083996, 0.020451, 0.046808, 0.014203, 0.00086631, -2.1257e-05),
    10: (-3.7935, -0.044192, 0.030363, 0.076033, -0.065663, 0.0010774, 0.0087913, -0.0027561),
    11: (-0.98665, 0.17656, -0.047737, 0.032499, 0.0081716, -0.0066387, -0.0042885, 0.0016548),
    12: (-19.388, -0.1675, 0.092584, -0.065262, 0.038591, -0.012265, 0.0018974, -0.00011377),
    13: (-7.0245, -0.091811, 0.037813, -0.015147, 0.0044874, -0.00088932, 0.00010321, -5.1907e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.269, None),  # 1
    (1.495, 0.508, 1.535),
    (6.518, 0.111, None),
    (-24.155, 0.218, 1.65),
    (5.385, 0.184, None),  # 5
    (2.482, 0.221, 1.535),
    (2.525, 0.29, None),
    (-27.74, 0.237, 1.535),
    (-3.781, 0.407, None),
    (-0.902, 0.292, 1.535),  # 10
    (-0.89, 0.102, None),
    (2.042, 0.643, 1.53),
    (1.183, 0.7, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.691, None),  # 15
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
