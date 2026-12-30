"""Scanner reading lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.026887, -1.3132e-06, 2.0819e-09, -2.94016e-11, 2.1963e-14),
    10: (-0.075049, 3.2428e-06, -9.56333e-09, 1.14013e-10, -2.1065e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.763, 6.029, 1.816),  # 1
    (119.022, 2.397, 1.84666),
    (44.056, 0.1, None),
    (16.271, 3.456, 1.84666),
    (10.708, 11.906, None),  # 5
    (-9.425, 2.537, 1.84666),
    (-12.983, 0.1, None),
    (-122.993, 1.429, 1.84666),
    (120.723, 5.378, 1.816),
    (-19.791, 27.96, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 0.006011626, None),  # 12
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
