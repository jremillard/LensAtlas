"""Camera lens, 8 elements, 5.95 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (-0.4, -0.00044138, -8.9004e-06, -1.8901e-07, -2.0482e-09, -3.615e-11, -2.1958e-14, 8.93836e-15, -1.9534e-15),
    14: (0.0, -0.00034075, 1.05e-06, 9.7822e-09, -1.1862e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (25.546, 1.51, 1.43875),  # 1
    (7.305, 2.83, None),
    (16.133, 1.13, 1.51633),
    (5.011, 9.91, None),
    (15.571, 1.87, 1.816),  # 5
    (0.0, 7.45, None),
    (0.0, 3.7, None),
    (0.0, 1.89, 1.497),
    (-7.542, 1.33, 1.72047),
    (-26.005, 0.1, None),  # 10
    (9.634, 1.05, 1.834),
    (6.84, 2.09, 1.497),
    (139.168, 2.02, None),
    (39.054, 1.79, 1.497),
    (-14.913, 2.13, None),  # 15
    (0.0, 1.5, 1.54892),
    (0.0, 7.696695, None),  # 17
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
