"""Miniature camera lens, 4 elements, 4.4 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.795, 0.0327, -0.01456, 0.03887, -0.03533),
    2: (0.0, -0.01854, 0.008557, -0.1061, 0.06017),
    4: (0.0, -0.1134, -0.1658, 0.2016, -0.1472),
    5: (0.173, 0.0001133, -0.08589, 0.06315, 0.006474),
    6: (0.0, 0.2258, -0.1718, 0.07945, -0.008773),
    7: (-3.391, -0.02712, 0.01766, -0.00912, 0.002322),
    8: (-2.202, -0.07389, 0.0154, -0.001736, 9.395e-05),
    9: (-6.501, -0.03431, 0.003945, -0.0005062, 2.915e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.58, 0.67, 1.553),  # 1
    (5.075, 0.1, None),
    (0.0, 0.64, None),
    (-2.041, 0.42, 1.65),
    (-3.017, 0.3, None),  # 5
    (-1.64, 0.75, 1.523),
    (-1.135, 0.12, None),
    (2.594, 0.68, 1.523),
    (1.276, 1.07, None),
    (0.0, 0.15, 1.519),  # 10
    (0.0, 0.5, None),  # 11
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
