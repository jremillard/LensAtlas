"""Miniature camera lens, 5 elements, 3.392 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.12228, -0.020268, -0.0032093, -0.062545, 0.014958, -0.077274, 0.0),
    2: (-84.005, 0.010595, -0.024612, -0.048359, -0.32281, 0.44865, 0.0),
    4: (226.65, 0.038853, 0.16968, -0.50896, 0.64475, -0.18144, 0.0),
    5: (-7.1177, 0.11323, 0.27285, -0.53768, 0.71675, 0.013115, 0.0),
    6: (-2860.1, -0.015415, -0.098918, 0.21313, -0.21624, -0.15116, 0.0),
    8: (-165.2, -0.053759, 0.028354, -0.23139, 0.07561, 0.17044, -0.20452),
    9: (17.746, -0.01602, -0.0033696, -0.031589, 0.032587, -0.019109, 0.0044184),
    10: (-15.904, -0.24114, 0.07061, 0.014387, -0.0078137, 0.00032546, 0.00012257),
    11: (-7.1275, -0.14281, 0.057939, -0.021812, 0.0040942, -0.00027102, 5.7266e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2808, 0.6395, 1.53556),  # 1
    (-4.8972, 0.0, None),
    (0.0, 0.04, None),
    (15.6941, 0.3, 1.64),
    (1.7578, 0.2366, None),  # 5
    (14.5247, 0.355, 1.53556),
    (0.0, 0.3158, None),
    (-3.3848, 0.4651, 1.64),
    (-6.0164, 0.055, None),
    (1.4852, 0.5598, 1.53556),  # 10
    (1.2161, 0.1592, None),
    (0.0, 0.3, 1.62),
    (0.0, 0.484, None),  # 13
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
