"""Wide-angle camera lens without ghost images, f/2.3, example 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.066  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0209, -0.00275, 0.000266, -1.387e-05, 3.11e-07),
    4: (0.0, 0.00885, -0.0012, -0.000293, 0.0, 0.0),
    11: (-12.906, 0.0, 0.001715, 0.0, 0.0, 0.0),
    12: (0.0, 0.01185, 0.0004205, 0.0008997, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.91, 1.0, 1.77),  # 1
    (3.496, 3.05, None),
    (-4.086, 0.8, 1.53),
    (2.51, 1.024, None),
    (5.457, 1.75, 1.847),  # 5
    (-16.95, 1.811, None),
    (0.0, 0.206, None),
    (2.872, 2.25, 1.517),
    (-2.5, 0.5, 1.847),
    (0.0, 0.1, None),  # 10
    (4.041, 1.607, 1.53),
    (-2.684, 2.376, None),
    (0.0, 0.4, 1.52),
    (0.0, 0.125, None),  # 14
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
