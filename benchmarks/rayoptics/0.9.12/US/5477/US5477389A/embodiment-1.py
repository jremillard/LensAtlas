"""Photographic lens, 8 elements, 3.8 mm, f/0.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -3.9541e-05, -2.59e-09, -2.353e-09, 2.0854e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (25.181, 2.26, 1.7725),  # 1
    (8.264, 4.27, None),
    (44.052, 1.5, 1.83481),
    (9.92, 2.8, None),
    (-30.455, 1.1, 1.82333),  # 5
    (9.216, 6.34, 1.84666),
    (-18.87, 12.81, None),
    (285.71, 6.86, 1.71162),
    (-24.205, 0.1, None),
    (85.555, 1.5, 1.84666),  # 10
    (9.889, 8.48, 1.65983),
    (-61.772, 1.58, None),
    (17.22, 9.39, 1.7432),
    (-24.924, 5.0, None),
    (0.0, 6.0, 1.49782),  # 15
    (0.0, -0.0002110753, None),  # 16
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
