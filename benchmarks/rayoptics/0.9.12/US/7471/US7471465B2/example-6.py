"""Small fisheye lens, 5 elements, 0.63 mm, f/2.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.032  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (12.9992, 0.006383, -4.78e-05, -1.819e-06, 1.851e-07),
    4: (-2.5949, -0.01854, 0.008039, 0.002587, -4.816e-06),
    6: (-2.1167, -0.03109, -0.006505, 0.002853, 0.0002888),
    9: (-0.9364, -0.1389, 0.6319, -2.018, 0.0),
    10: (-1.8055, 0.2314, -0.3721, 0.6687, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.873, 0.8, 1.5251),  # 1
    (26.999, 2.216, None),
    (49.391, 0.6, 1.5251),
    (1.572, 0.948, None),
    (-4.553, 0.7, 1.5251),  # 5
    (1.648, 0.1, None),
    (2.629, 3.0, 1.9068),
    (3.738, 0.1, None),
    (0.966, 2.0, 1.5891),
    (-0.809, 0.5, None),  # 10
    (0.0, 0.3, 1.5163),
    (0.0, 0.275, None),  # 12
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
