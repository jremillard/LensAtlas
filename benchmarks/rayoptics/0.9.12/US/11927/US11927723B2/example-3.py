"""Wide-angle lens, 9 elements, 10.21 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000329512, -1.74347e-06, -5.39848e-08, 3.85932e-10),
    2: (0.0, 0.000852223, -1.67993e-05, 1.7058e-07, -4.79887e-10),
    15: (0.0, -0.000882748, 3.74824e-06, 0.0, 0.0),
    16: (0.0, -4.7511e-05, -1.27201e-05, 0.0, 0.0),
    17: (0.0, -0.000523871, 2.35842e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.941, 3.0, 1.55332),  # 1
    (33.254, 4.57, None),
    (48.223, 0.8, 2.001),
    (5.316, 9.16, None),
    (32.237, 0.5, 1.90366),  # 5
    (8.497, 1.74, 1.6727),
    (-9.508, 2.91, None),
    (0.0, 2.74, None),
    (35.331, 2.05, 1.497),
    (-9.796, 2.42, None),  # 10
    (-15.369, 4.6, 1.497),
    (-4.496, 0.91, 2.00272),
    (-15.623, 2.34, None),
    (60.499, 4.0, 1.6935),
    (147.527, 0.1, None),  # 15
    (9.263, 3.52, 1.76802),
    (485.398, 2.37, None),
    (0.0, 1.0, 1.51633),
    (0.0, 1.0, None),  # 19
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[16:-1])
print(json.dumps(out))
