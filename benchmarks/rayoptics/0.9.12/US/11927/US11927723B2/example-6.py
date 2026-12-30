"""Wide-angle lens, 8 elements, 10.22 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.18124e-05, 3.93509e-08, -4.48875e-09, 4.72429e-12),
    14: (507.374, -0.00143699, 1.18112e-05, 0.0, 0.0),
    15: (0.0, 0.00031223, 1.59987e-05, 0.0, 0.0),
    16: (0.0, 0.00104756, -1.42433e-05, 0.0, 0.0),
    17: (0.0, -0.00149533, 1.20727e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.188, 3.2, 1.76802),  # 1
    (24.199, 3.29, None),
    (-228.889, 6.96, 2.001),
    (10.02, 8.81, None),
    (-18.328, 2.5, 1.92119),  # 5
    (-11.757, 9.91, None),
    (0.0, 2.86, None),
    (8.135, 2.42, 1.497),
    (-24.121, 1.42, None),
    (-38.446, 4.0, 1.497),  # 10
    (-7.326, 0.23, None),
    (-6.263, 1.0, 1.8081),
    (-46.926, 1.95, None),
    (111.969, 3.81, 1.76802),
    (-7.016, 0.76, None),  # 15
    (-13.261, 2.0, 1.76802),
    (544.894, 2.37, None),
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
