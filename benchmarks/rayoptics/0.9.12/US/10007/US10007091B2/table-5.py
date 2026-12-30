"""Miniature camera lens, 6 elements, 4.276 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.6898, 0.015972, 0.008764, -0.00051, 0.001565, 0.001915, -0.00286),
    3: (1.794042, -0.0261, 0.006236, 0.016396, -0.04751, 0.040703, -0.0169),
    4: (-59.4441, -0.12713, 0.059558, 0.017351, -0.04555, 0.015875, -0.0004),
    5: (-14.636, -0.08857, 0.064709, -0.00422, 0.03996, -0.06167, 0.027112),
    6: (0.0, -0.01321, -0.0333, 0.016009, 0.017941, -0.02798, 0.010209),
    7: (-4.15704, 0.016763, -0.01187, -0.01002, 0.008227, -0.00394, 0.001412),
    8: (-2.35523, 0.123794, -0.12571, 0.093039, -0.03497, 0.007437, -0.00081),
    9: (-3.60075, 0.020482, -0.04724, 0.037527, -0.00703, -0.00049, 0.000164),
    10: (-0.47867, -0.04419, 0.001175, -0.00354, 0.001381, -0.00027, 2.2e-05),
    11: (0.0, 0.088018, -0.05608, 0.015124, -0.00246, 0.000216, -7.4e-06),
    12: (0.0, -0.06576, 0.011729, -0.0006, -2.1e-05, 3.46e-06, -1.2e-07),
    13: (-11.1135, -0.04076, 0.006544, -0.00074, 7.7e-05, -6.5e-06, 2.39e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.316141, None),  # 1
    (1.91552, 0.457334, 1.658),
    (3.872415, 0.310759, None),
    (6.148997, 0.214675, 1.64),
    (3.420655, 0.249747, None),  # 5
    (8.468975, 0.635668, 1.544),
    (-4.057522, 0.372826, None),
    (-0.987937, 0.366003, 1.64),
    (-1.478943, 0.079935, None),
    (2.3519, 0.576456, 1.535),  # 10
    (52.433536, 0.646401, None),
    (-56.592211, 0.488234, 1.535),
    (2.417712, 0.25, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.638283, None),  # 15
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
