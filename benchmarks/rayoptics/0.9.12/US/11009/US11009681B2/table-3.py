"""Miniature camera lens, 5 elements, 1.8922 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.095  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -0.002756, -0.0003535, -1.616e-05, 1.198e-05, -1.608e-06),
    4: (-200.003, 0.0008959, -0.0006752, 0.0004503, -9.97e-05, 1.074e-06),
    8: (-0.807, -0.001867, -0.038, 0.055, -0.045, 0.013),
    10: (3.359, -0.043, 0.046, -0.014, 0.0004684, 0.0009531),
    11: (-0.285, -0.044, 0.06, -0.056, 0.041, -0.013),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (26.605, 1.45, 1.7),  # 1
    (2.615, 1.604, None),
    (-125.547, 3.284, 1.68),
    (73.522, 1.708, None),
    (4.773, 3.282, 1.59),  # 5
    (-4.773, 0.162, None),
    (0.0, -0.074, None),
    (3.451, 1.665, 1.57),
    (-2.438, 0.083, None),
    (-5.183, 0.473, 1.62),  # 10
    (2.309, 1.073, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.53, None),
    (0.0, 0.4, 1.5),
    (0.0, 0.2, None),  # 15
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
