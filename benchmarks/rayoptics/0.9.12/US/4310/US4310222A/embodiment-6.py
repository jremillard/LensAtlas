"""Retrofocus wide-angle lens, 12 elements, 5.52 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0001099, -1.747e-07, -1.411e-11, 6.88e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (47.3142, 2.3, 1.6968),  # 1
    (14.9039, 4.613, None),
    (46.113, 4.0, 1.60311),
    (46.113, 1.0, None),
    (21.4146, 1.0, 1.6968),  # 5
    (8.4483, 5.667, None),
    (577.663, 1.5, 1.6968),
    (7.603, 9.482, 1.60342),
    (-220.61, 1.3, None),
    (30.088, 6.54, 1.60342),  # 10
    (-13.4264, 1.0, 1.6968),
    (-16.0569, 1.672, None),
    (-10.9266, 1.0, 1.7725),
    (-18.0916, 1.7, None),
    (131.185, 5.98, 1.59551),  # 15
    (35.313, 0.92, None),
    (-488.534, 0.7, 1.92286),
    (16.7051, 3.605, 1.48749),
    (-11.9702, 0.15, None),
    (23.5131, 2.961, 1.7725),  # 20
    (-31.1174, 17.4, None),  # 21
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
