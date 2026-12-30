"""Miniature camera lens, 3 elements, 3.909 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0071083, 0.0083355, -0.0043965, 0.0015236),
    2: (0.0, 0.0048178, 0.077795, -0.11808, 0.082135),
    4: (0.0, -0.067192, 0.0075859, -0.045131, -0.0015867),
    5: (0.0, 0.057645, 0.0064121, -0.012843, 0.027561),
    6: (-0.84851, 0.34428, 0.14586, -0.13119, 0.071148),
    7: (-0.80786, 0.13217, 0.045573, -0.02342, 0.0052064),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.946, 1.063, 1.53048),  # 1
    (2.908, 0.461, None),
    (0.0, 0.369, None),
    (25.898, 1.214, 1.53048),
    (-1.222, 0.719, None),  # 5
    (-0.512, 0.864, 1.5834),
    (-0.791, 0.3, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.4897262, None),  # 9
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
