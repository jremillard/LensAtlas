"""Infrared projection lens, 3 elements, 4.99 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.2742, 0.013875, 0.052786, -0.65696, 2.9206, -6.0432, 6.1794, -2.5428),
    4: (-169.11, 0.13776, -0.2029, 0.27933, 0.43081, -2.8168, 4.1303, -2.1983),
    5: (-34.863, -2.7815, 38.359, -667.69, 8284.0, -64380.0, 272030.0, -472000.0),
    6: (1.3533, 2.1378, -13.383, -154.77, 9030.2, -141890.0, 991280.0, -2600000.0),
    7: (-104.2, -1.6499, 14.976, -141.23, 894.39, -3458.0, 7131.4, -5877.3),
    8: (-1.6517, -0.60543, 1.9897, -12.642, 38.353, -61.002, 37.651, -0.75),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.475, None),  # 1
    (0.0, -0.475, None),
    (0.95, 0.729, 1.6125),
    (6.244, 0.688, None),
    (-1.054, 0.25, 1.6125),  # 5
    (0.671, 0.592, None),
    (-1.931, 0.708, 1.6125),
    (-0.747, 0.542, None),  # 8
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
