"""Miniature camera lens, 4 elements, 4.47 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.811937, 0.0156425, 0.0647889, -0.241681, 0.607479, -0.947937, 0.779368, -0.264478),
    3: (17.1037, 0.0158107, -0.023881, -0.0792954, 0.290103, -0.943262, 1.14564, -0.457426),
    4: (95.28, 0.0397654, 0.0048122, -0.0777967, 0.445609, -1.54609, 1.92714, -0.784276),
    5: (-22.005, 0.187173, -0.0539089, -0.10629, 0.839435, -1.63419, 1.37236, -0.330834),
    7: (6.00641, -0.174767, 0.357886, -1.15608, 2.22283, -2.34596, 1.4215, -0.406369),
    8: (-34.0456, -0.373038, 0.391514, -0.358871, 0.154522, 0.0453333, -0.0504446, 0.00856125),
    9: (-6.60094, -0.246727, 0.0735557, -0.00712087, 0.000205192, -4.3708e-06, -1.89178e-05, 3.62066e-06),
    10: (-4.52613, -0.175824, 0.073217, -0.0238863, 0.00421842, -9.44743e-05, -9.76173e-05, 1.18045e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.267, None),  # 1
    (1.48448, 0.948, 1.544),
    (-8.02, 0.04, None),
    (-20.8166, 0.25, 1.64),
    (2.68751, 0.242, None),  # 5
    (0.0, 0.338, None),
    (-2.71458, 0.497, 1.64),
    (-3.1393, 0.572, None),
    (1.67514, 0.532, 1.544),
    (1.39017, 0.5, None),  # 10
    (0.0, 0.3, 1.516),
    (0.0, 0.673, None),  # 12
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
