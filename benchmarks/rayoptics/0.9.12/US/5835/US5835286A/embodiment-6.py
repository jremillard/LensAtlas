"""Camera lens, 8 elements, 50.5 mm, f/1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.1318e-06, -2.772e-09, 4.692e-13, -1.3163e-15),
    4: (0.0, -7.9524e-07, 1.2992e-08, -5.0088e-11, 2.1119e-13),
    13: (0.0, -6.8955e-07, 3.525e-09, -3.3959e-11, 6.9315e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (62.4148, 1.8, 1.56138),  # 1
    (30.813, 0.1, None),
    (26.0954, 14.7864, 1.8044),
    (26.8226, 1.8765, None),
    (41.4971, 1.8, 1.801),  # 5
    (16.4341, 9.2949, 1.6779),
    (2305.3043, 1.998, None),
    (0.0, 3.0729, None),
    (-84.1437, 1.8, 1.63636),
    (26.4346, 6.2612, 1.7725),  # 10
    (-1371.283, 0.1, None),
    (79.493, 6.0942, 1.788),
    (-49.8061, 22.2158, None),
    (-20.5542, 1.8, 1.48749),
    (-106.7565, 7.06, None),  # 15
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
