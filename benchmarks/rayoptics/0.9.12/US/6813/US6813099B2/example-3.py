"""Miniature camera lens, 4 elements, 5.309 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-3.6947, -0.0200408, 0.00593561, 0.000522016, -0.000238137, 0.0),
    4: (-0.846375, -0.0202564, 0.0162756, -0.00414965, 0.000666591, 0.0),
    5: (-0.81056, 0.063171, 0.00041453, 0.0043047, -0.0023821, 0.0003813),
    6: (-0.46969, 0.015016, 0.009944, -0.0023305, 0.00039258, -2.8634e-05),
    7: (-8.06986, -0.0122203, -0.00110253, 0.000297022, -1.61617e-05, -1.33104e-06),
    8: (-4.9542, -0.0149047, 0.000729589, -0.000284963, 4.02284e-05, -2.14994e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.227, 1.27, 1.6968),  # 1
    (-87.05, 0.44, None),
    (-3.364, 1.4, 1.525),
    (-1.626, 0.35, None),
    (-1.021, 0.9, 1.583),  # 5
    (-2.147, 0.1, None),
    (2.462, 1.1, 1.525),
    (2.283, 1.0, None),
    (0.0, 0.3, 1.51633),
    (0.0, 0.508379, None),  # 10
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
