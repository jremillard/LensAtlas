"""Camera lens, 6 elements, 5.4 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0013536, -2.0128e-05, 1.9772e-06),
    11: (-1.0, -0.00039891, 9.724e-06, -4.4165e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.119, 1.2, 1.6691),  # 1
    (2.944, 2.12, None),
    (14.9, 1.8, 1.84666),
    (-158.0, 1.54, None),
    (0.0, 2.87, None),  # 5
    (-11.166, 2.3, 1.58913),
    (-5.31, 0.1, None),
    (16.042, 2.65, 1.7725),
    (-8.263, 1.2, 1.84666),
    (21.273, 0.51, None),  # 10
    (9.969, 2.15, 1.755),
    (-128.547, 3.54, None),
    (0.0, 5.0, 1.51633),
    (0.0, 0.004345, None),  # 14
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[11:-1])
print(json.dumps(out))
