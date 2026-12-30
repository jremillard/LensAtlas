"""Infrared projection lens, 4 elements, 4.8 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.84403, -0.010677, -0.018032, -0.076615, 0.013092, 0.0, 0.0),
    4: (-326.22, 0.02601, -0.014891, 0.019209, -0.015576, 0.0, 0.0),
    5: (16.912, 0.047586, 0.094453, 0.060812, 0.011717, 0.0022304, -0.1302),
    6: (-73.427, -0.04711, -0.092715, 0.059737, 0.034487, -0.040669, -0.061812),
    7: (19.126, -0.67094, 2.2042, 1.102, -46.783, 356.77, -144.3),
    8: (-3.0145, 1.5973, 8.3575, -84.614, 224.72, 4597.0, -27594.0),
    9: (55.651, 0.079115, -1.0659, 4.2545, -4.5758, 2.2936, 1.6728),
    10: (-0.86108, -0.32845, 0.56358, -2.1332, 2.8358, 0.77635, -1.7925),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.226, None),  # 1
    (0.0, -0.226, None),
    (1.314, 0.598, 1.6809),
    (-97.791, 0.036, None),
    (4.263, 0.327, 1.6112),  # 5
    (4.808, 0.608, None),
    (-2.03, 0.25, 1.6112),
    (0.568, 0.779, None),
    (-5.179, 0.513, 1.6112),
    (-0.917, 0.398, None),  # 10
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
