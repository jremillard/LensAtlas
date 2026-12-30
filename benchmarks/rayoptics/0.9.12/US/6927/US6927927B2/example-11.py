"""Miniature camera lens, 3 elements, 3.467 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.01505, 0.0017624, -0.00028942, 0.00015435),
    2: (0.0, 0.12063, 0.053318, -0.034519, 0.1536),
    4: (0.0, 0.021812, 0.013669, 0.0089058, -0.010085),
    5: (-0.89031, 0.13179, -0.087983, 0.039597, -0.0051378),
    6: (0.0, -0.098804, 0.025381, -0.0041254, -0.00074291),
    7: (-6.0, -0.069548, 0.027279, -0.0076305, 0.00073965),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.914, 1.633, 1.5834),  # 1
    (2.253, 0.545, None),
    (0.0, 0.3, None),
    (5.484, 2.097, 1.53048),
    (-0.992, 0.1, None),  # 5
    (6.928, 0.7, 1.5834),
    (1.261, 1.0, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.702295, None),  # 9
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
