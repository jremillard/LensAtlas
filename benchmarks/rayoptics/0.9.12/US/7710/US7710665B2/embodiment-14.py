"""Miniature camera lens, 5 elements, 5.637 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.7374578, 0.010700196, -0.00065467973, 0.0010509947, -0.00035469083, 0.0, 0.0),
    2: (-7.2949803, 0.0054650406, -0.00084620505, 0.00075576762, -0.00029602643, 0.0, 0.0),
    6: (-26.584131, -0.0086367117, -0.0063076341, -0.0013585636, 0.0012382542, -0.00016454044, 0.0),
    7: (-4.8592648, -0.072215449, 0.026070742, -0.0072658522, 0.0007894185, 8.1692928e-05, 0.0),
    8: (-337.32185, -0.052360664, -0.0015133003, 0.0069461443, -0.0021219507, 0.00028397875, -1.4416653e-05),
    9: (-6.9368384, -0.038836165, 0.007698616, -0.0010164908, 6.4937792e-05, -1.7657091e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.7881, 1.291, 1.5891),  # 1
    (-6.6148, 0.06, None),
    (-7.2035, 0.4, 1.6259),
    (2.7597, 0.641, 1.62),
    (4.7297, 0.677, None),  # 5
    (-13.4886, 1.437, 1.53),
    (-1.1462, 0.1, None),
    (-6.2295, 0.759, 1.53),
    (1.4829, 1.0, None),
    (0.0, 0.145, 1.5168),  # 10
    (0.0, 0.693, None),  # 11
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
