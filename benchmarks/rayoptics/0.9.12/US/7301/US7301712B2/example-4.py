"""Miniature camera lens, 3 elements, 3.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (151.6475, -0.21628, 0.30208, -1.2104, 0.71578),
    3: (-2.9151, -0.20522, -0.022638, 0.059992, -0.095552),
    4: (3.6058, 0.052938, -0.048469, 0.044066, 0.002417),
    5: (-6.2499, -0.019244, 0.042544, -0.033552, 0.0097446),
    6: (0.0, -0.11018, 0.098531, -0.040642, 0.0046017),
    7: (-5.6092, -0.03711, -0.00011639, 0.010065, -0.0030086),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (-12.6294, 1.073, 1.52542),
    (-0.7143, 0.1409, None),
    (-2.957, 0.6, 1.58423),
    (0.8935, 0.3713, None),  # 5
    (3.345, 1.3104, 1.52542),
    (-2.1798, 0.5, None),
    (0.0, 1.0, 1.51633),
    (0.0, 0.695, None),  # 9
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
