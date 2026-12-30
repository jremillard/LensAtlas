"""Dot projector lens, 2 lenses, 3.39 mm, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0265, 0.066779, -0.21533, 0.67938, -3.4057, 6.8954, -3.9692, -4.5296),
    2: (0.3806, 0.67146, -0.63408, 25.15, -131.73, 63.999, 2852.9, -8040.9),
    3: (11.6217, -0.066496, -0.10255, 1.5182, -16.356, 85.757, -220.34, 233.36),
    4: (0.0213, 0.02174, 0.021568, 0.00081556, 0.00074412, 0.11502, -0.15533, 0.11233),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.8018, 0.6483, 1.79),  # 1
    (0.7373, 1.1871, None),
    (-2.1719, 1.0644, 1.49),
    (-0.9717, 0.05, None),
    (0.0, 1000.0, None),  # 5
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
