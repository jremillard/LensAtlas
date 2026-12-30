"""Miniature camera lens, 3 elements, 1.57 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.078  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.425, 0.041692, 0.40364, -13.354, -45.796, 146.74, 0.0, 0.0),
    3: (-1.0, -0.91365, -3.6568, 6.809, -254.74, 901.07, 0.0, 0.0),
    4: (-0.75782, -0.49133, -22.217, 268.19, -1719.3, 4320.0, 0.0, 0.0),
    5: (1.7359, -1.9236, 10.152, -27.468, 82.052, -109.4, 73.301, 0.0),
    6: (-3.0988, -2.3795, 5.6827, -8.1379, 6.6061, -2.1887, 0.0, 0.0),
    7: (-2.458, -1.4298, 2.7731, -3.4201, 1.7988, 0.46538, -1.0807, 0.39808),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.038, None),  # 1
    (0.799, 0.346, 1.544),
    (-9.762, 0.222, None),
    (-0.756, 0.388, 1.64),
    (-1.338, 0.158, None),  # 5
    (0.606, 0.349, 1.544),
    (0.57, 0.3, None),
    (0.0, 0.15, 1.517),
    (0.0, 0.157, None),  # 9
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
