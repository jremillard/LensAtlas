"""Retrofocus wide-angle lens, 11 elements, 5.52 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0001111, -1.823e-07, -6.583e-11, 6.906e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (49.0189, 2.3, 1.6968),  # 1
    (15.0921, 4.48, None),
    (47.2056, 4.0, 1.60311),
    (47.2056, 1.0, None),
    (21.34, 1.0, 1.6968),  # 5
    (8.3649, 5.685, None),
    (514.905, 1.5, 1.6968),
    (7.745, 9.46, 1.60342),
    (-139.463, 1.3, None),
    (33.6069, 7.295, 1.60342),  # 10
    (-16.1228, 1.6, None),
    (-10.9129, 1.0, 1.7725),
    (-18.1377, 1.7, None),
    (131.723, 6.376, 1.59551),
    (35.387, 0.927, None),  # 15
    (-489.874, 0.7, 1.92286),
    (16.7027, 3.684, 1.48749),
    (-11.9649, 0.15, None),
    (23.5946, 2.925, 1.7725),
    (-31.1173, 17.2, None),  # 20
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
