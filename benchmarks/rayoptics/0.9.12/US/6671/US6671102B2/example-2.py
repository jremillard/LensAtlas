"""Wide-angle projection lens, 21.5 mm, F/1.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (-1.249, 4.418e-06, 2.447e-08, -7.001e-11, 2.413e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (46.638, 2.2, 1.812),  # 1
    (26.646, 2.92, None),
    (38.834, 6.05, 1.839),
    (-1115.835, 2.47, None),
    (62.993, 1.55, 1.518),  # 5
    (14.301, 6.83, None),
    (-32.483, 1.2, 1.489),
    (28.561, 2.21, None),
    (44.422, 12.94, 1.839),
    (-47.261, 9.3, None),  # 10
    (28.938, 6.03, 1.699),
    (-40.3, 0.1, None),
    (305.787, 1.2, 1.624),
    (21.61, 7.21, None),
    (-15.35, 1.05, 1.768),  # 15
    (39.21, 6.98, 1.605),
    (-25.194, 0.2, None),
    (-1602.563, 3.4, 1.527),
    (-35.0877192982, 0.1, None),
    (56.824, 6.3, 1.705),  # 20
    (-44.379, 3.84, None),
    (0.0, 25.61, 1.518),
    (0.0, 0.09, None),
    (0.0, 0.23, 1.763),
    (0.0, 0.09, None),  # 25
    (0.0, 0.5, 1.542),
    (0.0, 0.09, None),
    (0.0, 0.37, 1.462),
    (0.0, 4.727003, None),  # 29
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
