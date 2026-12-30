"""Miniature camera lens, 3 elements, 4.48 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.64052971, -0.0025176297, 0.014873782, -0.013524321, 0.0047745052),
    2: (1.4982203, -0.01318375, 0.0081737234, -0.014045167, 0.019222229),
    4: (0.022842, 0.0045326867, -0.21564584, 0.17884819, -0.12781283),
    5: (0.2334613, -0.012983852, -0.01461719, -0.0093859672, 0.0067788275),
    6: (-5.0, -0.23227104, 0.057072422, 0.00015872553, -0.0009276617),
    7: (-7.0, -0.10446996, 0.020883036, -0.0025247656, 9.5140585e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.922, 0.871, 1.62971),  # 1
    (6.04, 0.215, None),
    (0.0, 0.881, None),
    (-3.736, 0.794, 1.5834),
    (-2.547, 0.346, None),  # 5
    (4.21, 0.6, 1.53048),
    (1.563, 0.483, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.388976, None),  # 9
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
