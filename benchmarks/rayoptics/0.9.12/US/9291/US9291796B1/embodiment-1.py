"""Miniature camera lens, 4 elements, 2.471 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-27.2, 1.5, -6.93, 22.4, -38.4, 24.6, 0.0),
    2: (19.2, -0.275, -1.25, 7.08, -12.1, 5.81, 0.0),
    3: (59.7, -0.312, -1.73, 9.09, -14.6, 7.43, 0.0),
    4: (3.37, 0.0836, -0.802, 2.87, -3.32, 1.38, 0.0),
    5: (6.84, 0.294, -0.423, 0.687, -0.63, 0.285, 0.0),
    6: (-4.39, -0.242, 0.35, -0.394, 0.418, -0.166, 0.0),
    7: (-0.501, -0.371, 0.136, 0.0047, -0.0108, 0.00155, -1.33e-05),
    8: (-4.79, -0.172, 0.0768, -0.0246, 0.00365, -0.000129, -2.28e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.26251, 0.465, 1.545),  # 1
    (7.65953, 0.046, None),
    (5.73675, 0.24, 1.651),
    (2.42072, 0.378, None),
    (-2.71423, 0.607, 1.545),  # 5
    (-0.69373, 0.102, None),
    (2.21222, 0.352, 1.545),
    (0.61333, 0.4, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.458, None),  # 10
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
