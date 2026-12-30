"""Near-infrared lens, 4 elements, 3.7999 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.332, 0.0188, -0.0885, 0.299, -0.265),
    2: (0.0, 0.0843, -0.0534, 0.00359, 0.0),
    4: (3.12, 0.319, -0.84, 0.0, 0.0),
    5: (1.67, 0.675, 4.41, 0.0, 0.0),
    6: (8.23, 0.564, 0.0, 0.0, 0.0),
    7: (0.0, 0.00828, -3.63, 26.0, 0.0),
    8: (0.0, -1.44, 0.244, 0.0, 0.0),
    9: (0.0, -2.05, 6.47, -2.27, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.76, 0.608, 1.6175),  # 1
    (6.61, 0.08, None),
    (0.0, 0.02, None),
    (1.2, 0.282, 1.6175),
    (0.567, 0.274, None),  # 5
    (-0.921, 0.281, 1.6175),
    (0.525, 0.237, None),
    (-148.0, 0.419, 1.6175),
    (-0.789, 0.1, None),
    (0.0, 0.3, 1.5085),  # 10
    (0.0, 0.1, None),  # 11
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
