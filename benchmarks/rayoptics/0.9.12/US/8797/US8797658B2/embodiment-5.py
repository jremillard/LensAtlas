"""Miniature camera lens, 3 elements, 2.93 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.3579, 0.1225, -0.19158, -0.47555, 4.481, -14.445, 0.0),
    3: (-4.8415, -0.19973, -0.12521, -1.7803, -0.20968, -0.5355, 0.0),
    4: (-0.83277, -0.38912, 0.40893, 1.6316, -16.319, 4.0529, 45.102),
    5: (4.0593, -0.25022, 0.9465, -0.35211, -1.2611, 2.3783, -0.9784),
    6: (-4.738, -0.35614, 0.28194, -0.093091, -0.012499, 0.0098036, -0.00026804),
    7: (-4.2132, -0.27876, 0.19792, -0.089753, 0.017685, -0.0004718, -0.00045338),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.105, None),  # 1
    (1.092, 0.433, 1.566),
    (14.454, 0.34, None),
    (-1.172, 0.591, 1.634),
    (-2.57, 0.483, None),  # 5
    (1.083, 0.489, 1.544),
    (0.999, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.412, None),  # 9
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
