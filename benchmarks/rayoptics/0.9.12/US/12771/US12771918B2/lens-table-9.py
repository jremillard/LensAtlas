"""Camera lens, 10 elements, 9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.45  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-7.15, 0.000382, -4.2e-05, 1e-06, -7.51e-09, 2.49e-11),
    2: (-0.635, -0.00226, -4.1e-05, 4e-06, -1.02e-07, 1.21e-09),
    5: (0.0, -0.000383, 2e-06, -1.37e-07, 0.0, 0.0),
    6: (0.0, -0.000369, -4e-06, -1.44e-07, 0.0, 0.0),
    10: (0.0, -0.000176, 1.5e-05, -3.82e-07, 0.0, 0.0),
    11: (0.0, -0.000494, 3.3e-05, -1e-06, 0.0, 0.0),
    14: (0.0, -0.00115, 8.2e-05, -1e-06, 0.0, 0.0),
    15: (0.0, -0.00099, 5e-05, -1e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.0, 4.3, 1.731),  # 1
    (4.333, 1.261, None),
    (11.915, 1.878, 1.762),
    (8.221, 1.129, None),
    (22.228, 3.127, 1.639),  # 5
    (18.206, 0.683, None),
    (-54.532, 4.089, 1.816),
    (-11.44, 2.726, None),
    (0.0, 1.8, None),
    (10.652, 2.618, 1.537),  # 10
    (17.378, 1.227, None),
    (14.047, 1.568, 1.538),
    (-16.089, 1.255, None),
    (-9.654, 2.353, 1.537),
    (-20.068, 0.2, None),  # 15
    (10.622, 3.187, 1.487),
    (-8.479, 1.0, 1.699),
    (14.744, 0.2, None),
    (8.111, 4.073, 1.528),
    (71.909, 1.429, None),  # 20
    (0.0, 0.58, 1.517),
    (0.0, 0.15, None),
    (0.0, 0.5, 1.517),
    (0.0, 0.54, None),  # 24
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
