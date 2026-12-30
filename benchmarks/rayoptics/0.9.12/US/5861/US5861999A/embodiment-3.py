"""Super wide angle camera lens, 7 elements, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.020485, -0.0025925, 0.00024634, -1.1119e-05),
    4: (0.0, 0.050708, -0.0052255, 0.0034087, -0.00073846),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.66, 0.364, 1.7725),  # 1
    (3.274, 1.637, None),
    (-8.06, 2.485, 1.49176),
    (3.032, 3.046, None),
    (-11.339, 0.655, 1.84666),  # 5
    (-3.881, 0.546, None),
    (0.0, 2.417, None),
    (28.148, 0.327, 1.84666),
    (3.022, 1.455, 1.51633),
    (-4.79, 0.036, None),  # 10
    (4.0, 0.327, 1.84666),
    (2.425, 1.637, 1.7725),
    (-11.318, 0.0, None),
    (0.0, 0.437, 1.51633),
    (0.0, 2.501, None),  # 15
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
