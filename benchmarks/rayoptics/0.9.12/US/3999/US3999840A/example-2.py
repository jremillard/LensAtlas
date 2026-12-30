"""Camera lens, 13 elements, 14.3 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.71  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.5263e-06, -7.4595e-10, 2.6068e-13, -1.5147e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (141.395, 5.0, 1.60311),  # 1
    (31.477, 22.77, None),
    (61.359, 6.0, 1.72151),
    (936.733, 2.5, 1.7725),
    (27.667, 8.466, None),  # 5
    (80.973, 5.0, 1.80518),
    (-88.739, 5.958, 1.64328),
    (0.0, 1.5, None),
    (0.0, 1.8, 1.51633),
    (0.0, 0.5, None),  # 10
    (20.662, 1.0, 1.7725),
    (9.627, 3.0, None),
    (16.95, 13.432, 1.48749),
    (-14.296, 3.0, None),
    (-28.095, 2.87, 1.62041),  # 15
    (21.179, 2.5, 1.72151),
    (89.099, 1.0, None),
    (-36.119, 1.0, 1.84666),
    (28.905, 7.0, 1.48749),
    (-16.098, 0.1, None),  # 20
    (66.585, 5.8, 1.7725),
    (-41.712, 36.5, None),  # 22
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
