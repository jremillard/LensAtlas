"""Wide-angle lens, 7 elements, 10.19 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 4.94983e-05, -7.98981e-07, 0.0),
    2: (0.0, 0.000187777, -1.69133e-06, 1.57584e-08),
    12: (507.374, -0.00143699, 1.18112e-05, 0.0),
    13: (0.0, -0.000187271, 2.43586e-05, 0.0),
    14: (0.0, 6.77818e-05, 8.73334e-06, 0.0),
    15: (0.0, -0.00243181, 3.81106e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.211, 2.5, 1.49171),  # 1
    (22.019, 8.09, None),
    (-184.149, 3.0, 1.6727),
    (6.662, 9.47, None),
    (73.659, 1.03, 1.8707),  # 5
    (-15.158, 4.34, None),
    (0.0, 3.1, None),
    (14.557, 1.41, 1.497),
    (-15.016, 4.19, None),
    (-6.284, 0.46, 1.95906),  # 10
    (-28.261, 1.19, None),
    (111.969, 2.81, 1.5316),
    (-6.079, 0.1, None),
    (60.016, 4.0, 1.5316),
    (788.576, 2.38, None),  # 15
    (0.0, 1.0, 1.51633),
    (0.0, 1.0, None),  # 17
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[14:-1])
print(json.dumps(out))
