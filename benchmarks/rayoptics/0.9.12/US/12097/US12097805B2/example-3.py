"""Camera lens, 7 elements, 14.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.73  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.4951006, -0.000228, 2.47e-06, -2.16e-08, 6.87e-11, -5.44e-14),
    2: (3.304494, -0.000453, 1.05e-05, -1.46e-07, 1.04e-09, -2.86e-12),
    14: (0.0, -0.00205, 0.000268, -2.65e-05, 1.2e-06, -2.04e-08),
    15: (0.0, -0.0118, 0.000986, -4.88e-05, 1.25e-06, -1.23e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.3, 4.54, 1.861),  # 1
    (29.93, 2.11, None),
    (-78.81, 1.05, 1.963),
    (41.3, 2.25, None),
    (-54.67, 0.88, 1.963),  # 5
    (56.88, 3.51, None),
    (-99.86, 3.23, 1.923),
    (-17.38, 10.33, None),
    (0.0, 0.84, None),
    (8.26, 2.011795757, 1.628),  # 10
    (-6.64, 0.64, None),
    (-5.36, 0.31, 1.946),
    (-48.45, 1.56, None),
    (9.8, 4.48, 1.583),
    (-1000.0, 0.96, None),  # 15
    (0.0, 1.3, 1.516),
    (0.0, 1.0, None),  # 17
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
