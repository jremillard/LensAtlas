"""Projection lens, 5 elements, 16.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.85  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.001113, 4e-05, 6.261e-07, 3.147e-08, -2.881e-10),
    2: (-0.08321, 0.0001146, 6.685e-05, 2.589e-06, -5.9e-08),
    3: (-0.01518, 0.0003529, 2.023e-06, 5.167e-07, 2.944e-08),
    4: (-0.04314, -0.0001926, -2.314e-05, -1.868e-08, -6.877e-08),
    5: (-2.945, -0.001271, 7.105e-05, 3.07e-06, -1.689e-07),
    6: (-0.1503, 0.001067, 3.314e-05, 5.425e-07, 2.83e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.225, 6.31, 1.63191),  # 1
    (3.794, 1.07, None),
    (6.68, 1.84, 1.8061),
    (11.98, 1.4, None),
    (-5.463, 2.18, 1.63191),  # 5
    (-10.814, 0.47, None),
    (33.93, 4.23, 1.497),
    (-6.39, 0.5, None),
    (0.0, 0.7, 1.51007),
    (0.0, 12.47, None),  # 10
    (11.07, 3.0, 1.84666),
    (16.07, 1.6, None),
    (0.0, 0.62, 1.51007),
    (0.0, 0.0, None),  # 14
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
