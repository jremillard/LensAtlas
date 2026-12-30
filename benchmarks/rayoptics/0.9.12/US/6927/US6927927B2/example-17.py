"""Miniature camera lens, 3 elements, 5.414 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.83206, 0.0043888, 0.00028598, 0.00032325, -0.00024401),
    2: (-8.3024, -0.0029787, -0.0020862, -0.0010682, 0.00034571),
    4: (0.2492, 0.0029931, -0.049256, 0.023979, 0.00079079),
    5: (-0.46325, -0.02329, 0.0052301, 0.0010769, 0.00044801),
    6: (1.0, -0.066312, 0.015524, -0.0015169, -3.8654e-05),
    7: (-7.0, -0.025548, 0.0014515, -2.5702e-05, -8.0128e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.566, 1.227, 1.53048),  # 1
    (18.606, 0.369, None),
    (0.0, 0.935, None),
    (-1.834, 1.208, 1.53048),
    (-1.611, 0.1, None),  # 5
    (7.215, 1.581, 1.5834),
    (2.841, 0.5, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.8888677, None),  # 9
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
