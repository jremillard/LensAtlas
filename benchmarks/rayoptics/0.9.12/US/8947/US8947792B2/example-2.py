"""Compact projection lens, 7.2 mm, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.36  # no value depends on it
DISTANCE = 650.0  # of the object

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (0.0, 0.0015026, 0.0, -0.00072914, 0.0, 0.00015, 0.0, -1.6788e-05, 0.0, 0.0),
    2: (0.0, -0.0039738, 0.0, -0.0018621, 0.0, 0.00061335, 0.0, -0.00012238, 0.0, 0.0),
    7: (0.0, -0.00049174, 0.0, -1.3047e-05, 1.0378e-07, 5.6222e-07, 3.997e-09, -1.1084e-08, 2.0392e-09, -5.9369e-10),
    8: (0.0, 0.00099618, 0.0, -9.6471e-06, -1.9894e-06, 2.547e-07, 7.2949e-08, 6.7227e-09, 6.7573e-10, -8.0647e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.71, 2.82, 1.6336),  # 1
    (-26.17, 0.57, None),
    (0.0, 0.9, None),
    (-2.14, 0.6, 1.8467),
    (22.73, 3.33, 1.7725),  # 5
    (-4.38, 0.1, None),
    (6.97, 4.86, 1.5101),
    (-9.7, 2.61, None),
    (0.0, 6.1, 1.6385),
    (0.0, 0.0, None),  # 10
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
