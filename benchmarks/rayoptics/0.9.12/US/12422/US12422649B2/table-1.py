"""Camera lens, 5 elements, 16.276 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.81  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.7753, -0.00026132, -5.0403e-06, 5.4604e-08, -2.1957e-09, 2.7354e-11),
    2: (-0.5435, -0.00050086, -1.1586e-05, 1.2826e-07, -5.8298e-09, 1.1735e-10),
    4: (0.0, -0.00020722, -5.2275e-06, -1.3882e-07, 1.3956e-09, -1.6988e-10),
    5: (0.0, -9.9322e-05, -2.7354e-06, -1.2137e-07, 1.8727e-09, -4.6946e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.4964, 3.4715, 1.59),  # 1
    (7.1246, 6.7983, None),
    (0.0, 0.1, None),
    (21.9898, 4.9977, 1.59),
    (-12.593, 0.1, None),  # 5
    (11.8571, 2.8742, 1.5),
    (-21.6696, 4.8, 1.67),
    (7.018, 0.7613, None),
    (10.346, 5.29, 1.75),
    (14.2351, 0.5, None),  # 10
    (0.0, 0.55, 1.52),
    (0.0, 2.0, None),
    (0.0, 0.5, 1.52),
    (0.0, 1.1098, None),  # 14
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
# From surface 10, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[9:-1])
print(json.dumps(out))
