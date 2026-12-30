"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (17.7957, -0.027562, 0.018632, 0.005417),
    5: (0.0, -0.0009278, -0.032718, -0.0069954),
    6: (0.0, 0.12433, -0.05853, 0.0064773),
    7: (-0.6326, 0.0021163, 0.022047, -0.00045548),
    8: (-10.2521, -0.021092, -0.0071098, 0.0019136),
    9: (-5.5619, -0.025049, -0.00022085, 0.0001948),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.8735, 0.6993, 1.6516),  # 1
    (-30.6267, 0.2, None),
    (0.0, 0.4494, None),
    (-4.3919, 0.6, 1.58423),
    (13.84, 0.2291, None),  # 5
    (-6.2424, 0.8024, 1.52542),
    (-2.1432, 0.202, None),
    (2.4555, 1.1643, 1.52542),
    (2.1552, 1.7537, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.2, None),  # 11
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
