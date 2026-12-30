"""Lens of an electronic camera with a finder branch, 4.22 mm, f/2.5, table 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -0.0009, -1.34e-06, -1.99e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (22.606, 1.46, 1.84666),  # 1
    (0.0, 0.57, None),
    (-40.0, 1.3, 1.6691),
    (5.0, 13.24, None),
    (6.123, 1.5, 1.804),  # 5
    (-55.21, 0.59, None),
    (-9.763, 0.8, 1.68893),
    (5.0, 1.54, None),
    (11.19, 1.8, 1.72916),
    (-8.146, 0.8, None),  # 10
    (0.0, 5.6, 1.51633),
    (0.0, 0.79, None),
    (11.05, 2.0, 1.7725),
    (-11.05, 0.18, None),
    (-7.9, 0.8, 1.84666),  # 15
    (-128.179, 0.4, None),
    (0.0, 1.2, 1.51633),
    (0.0, 1.37, 1.49782),
    (0.0, 0.1, None),
    (0.0, 0.75, 1.51633),  # 20
    (0.0, 1.19, None),  # 21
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
