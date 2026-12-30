"""Infrared lens, 4 elements, 4.445 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.36889, -0.0062078, -0.0672, 0.11158, -0.10965, 0.034886),
    3: (-2.4207, 0.085293, -0.16764, 0.80729, -1.4196, 1.2978),
    5: (46.622, -0.029603, -0.16155, 0.61796, -0.86181, 0.66529),
    6: (-50.705, -0.050669, -0.046051, 0.20741, -0.40841, 0.43669),
    7: (-7.2612, -0.22125, 0.12355, -0.40046, 0.41312, -0.34437),
    8: (4.0417, -0.078337, 0.075, -0.034062, 0.015471, -0.0028597),
    9: (-36.141, -0.22157, 0.13687, -0.036937, 0.0049224, -0.00026314),
    10: (-40.876, -0.098465, 0.033099, -0.0073378, 0.00081625, -3.2649e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (1.274, 0.78, 1.5364),
    (2.767, 0.264, None),
    (0.0, 0.092, None),
    (29.428, 0.329, 1.6162),  # 5
    (70.818, 0.451, None),
    (-3.463, 0.435, 1.5364),
    (-3.246, 0.662, None),
    (-6.03, 0.671, 1.5364),
    (3.525, 0.529, None),  # 10
    (0.0, 0.21, 1.51),
    (0.0, 0.077, None),  # 12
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
