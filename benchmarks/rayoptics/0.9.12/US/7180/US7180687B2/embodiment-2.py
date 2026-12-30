"""Miniature camera lens, 3 elements, 4.69 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-21.3441, 0.0, -0.15404, 0.0, 0.012225, 0.0, 0.0015458, 0.0, 0.00057028),
    4: (-5.2433, 0.0, -0.12549, 0.0, 0.0084205, 0.0, -0.00069704, 0.0, -8.6342e-05),
    5: (-1.3226, 0.037477, -0.074257, -0.010112, -0.011407, 0.0096054, -0.00048564, 0.00271525, -0.001307),
    6: (-0.8845, 0.024171, -0.17325, 0.072439, -0.0010093, -0.013495, 0.0059329, -0.00078251, -3.2726e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.8987, 1.6, 1.713),  # 1
    (14.3176, 0.9, None),
    (-2.3376, 1.3, 1.50869),
    (-1.3881, 0.1, None),
    (2.9505, 0.8, 1.50869),  # 5
    (1.6148, 1.78, None),
    (0.0, 0.8, 1.5168),
    (0.0, -0.002254, None),  # 8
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
