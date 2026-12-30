"""Projection lens, 20 elements, 8.794 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 0.44  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.0288e-06, -4.8136e-10, 1.0203e-11, -1.2931e-14, 1.602e-17),
    3: (0.0, 2.7333e-05, -3.8931e-08, 3.0928e-11, 4.901e-14, -7.9231e-17),
    4: (-0.73246, 9.8048e-06, 1.5646e-07, -1.3118e-09, 1.4005e-12, 2.2631e-17),
    36: (0.0, -4.7344e-06, -3.765e-10, -6.809e-12, 1.0441e-14, -1.2792e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (45.972, 4.0, 1.812),  # 1
    (29.724, 6.0, None),
    (43.878, 3.5, 1.518),
    (11.246, 29.77, None),
    (-105.952, 2.0, 1.854),  # 5
    (25.424, 3.46, 1.597),
    (-16.525, 0.91, None),
    (-12.828, 2.0, 1.854),
    (54.446, 6.74, 1.597),
    (-16.459, 0.67, None),  # 10
    (101.319, 9.2, 1.44),
    (-24.889, 25.42, None),
    (95.263, 6.26, 1.816),
    (-115.913, 0.5, None),
    (27.076, 7.74, 1.812),  # 15
    (44.805, 20.83, None),
    (-37.907, 1.5, 1.591),
    (52.144, 26.73, None),
    (-135.773, 2.0, 1.658),
    (93.142, 2.48, None),  # 20
    (-174.924, 5.27, 1.854),
    (-39.13, 0.5, None),
    (43.367, 6.02, 1.856),
    (-349.973, 24.49, None),
    (0.0, 13.85, None),  # 25
    (-27.767, 2.0, 1.768),
    (66.244, 4.06, 1.597),
    (-31.732, 3.94, None),
    (-19.383, 1.5, 1.725),
    (95.059, 6.37, 1.597),  # 30
    (-30.892, 0.5, None),
    (-85.334, 3.54, 1.597),
    (-46.532, 0.5, None),
    (67.107, 9.34, 1.597),
    (-42.842, 0.5, None),  # 35
    (0.0, 3.4, 1.585),
    (-112.4, 2.5, None),
    (0.0, 32.0, 1.518),
    (0.0, 2.0, None),
    (0.0, 18.0, 1.812),  # 40
    (0.0, 13.46, None),  # 41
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
