"""Camera lens, 5 elements, 16.004 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.8  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-4.1084, -0.00073713, -2.2276e-05, 8.9991e-07, -2.3214e-08, 2.9046e-10),
    2: (-1.7756, -0.0010961, -2.0793e-05, 1.5105e-06, -4.8231e-08, 6.9288e-10),
    4: (0.0, -2.7953e-05, -2.6147e-07, 4.978e-09, 6.7265e-10, 6.5113e-12),
    5: (0.0, 0.0002396, 1.5436e-06, 2.456e-08, -5.5382e-10, 3.4112e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.4775, 1.6831, 1.59),  # 1
    (6.3033, 5.3732, None),
    (0.0, -0.173, None),
    (10.7406, 4.7164, 1.59),
    (-14.3999, 0.1, None),  # 5
    (20.5356, 3.2947, 1.5),
    (-13.9256, 4.6944, 1.67),
    (7.2325, 0.7613, None),
    (9.8042, 5.0, 1.75),
    (13.3262, 0.5, None),  # 10
    (0.0, 0.55, 1.52),
    (0.0, 2.5, None),
    (0.0, 0.5, 1.52),
    (0.0, 0.5021, None),  # 14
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
