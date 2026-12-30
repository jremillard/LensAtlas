"""Miniature camera lens, 4 elements, 1.0044 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.03772566, 1.208005, -108.957, 4350.349, -182262.8, 4309733.0, -49142490.0, 211835100.0, 0.0, 0.0),
    3: (24.82659, -2.896627, 84.7911, -6099.807, 247730.1, -5903811.0, 76272640.0, -415380700.0, 0.0, 0.0),
    5: (-3.098837, -8.069277, -104.0864, 8963.435, -322434.6, 6697130.0, -63157500.0, -50574250.0, 5400457000.0, -27862340000.0),
    6: (-4.311736, -21.68556, 456.0235, -7777.411, 86807.06, -584531.5, 2294314.0, -4241519.0, 1160409.0, 1649246.0),
    7: (-104.9793, -4.912998, 28.19338, -140.4312, 458.9767, -1705.293, -6215.813, 137071.6, -577838.4, 766083.2),
    8: (-11.09668, -5.429717, 40.29712, -252.1708, 1002.381, -2214.136, 1748.449, 187.421, 8991.064, -19835.25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.832964003, 0.178, 1.535),
    (-2.814919865, -0.011, None),
    (0.0, 0.192, None),
    (-0.417824581, 0.293, 1.535),  # 5
    (-0.206205191, 0.027, None),
    (2.866406055, 0.141, 1.671),
    (0.35317029, 0.091, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.399, None),  # 10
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
