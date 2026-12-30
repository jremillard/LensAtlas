"""Camera lens, 13 elements, 1 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1.0, 0.033887542, 0.00070454329, 0.00025439721),
    21: (-1.0, 0.11753, -0.010769779, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.42199, 0.104456, 1.62299),  # 1
    (1.3332, 0.415587, None),
    (8.84707, 0.124974, 1.62299),
    (1.9242, 0.269348, None),
    (-14.22209, 0.211897, 1.71736),  # 5
    (-2.47531, 0.011192, None),
    (3.11656, 0.090653, 1.744),
    (1.21412, 0.562944, None),
    (-1.06668, 0.111544, 1.7618),
    (-1.38211, 0.003731, None),  # 10
    (5.66302, 0.393949, 1.6779),
    (-1.76505, 0.007088, None),
    (1.46325, 0.503628, 1.744),
    (5.66302, 0.18541, 1.62004),
    (1.30473, 0.520789, None),  # 15
    (-8.11401, 0.253306, 1.63854),
    (-2.28707, 0.133182, 1.80518),
    (1.38211, 0.207047, 1.58913),
    (11.79684, 0.003731, None),
    (2.4933, 0.176456, 1.78831),  # 20
    (17.30998, 0.017907, None),
    (6.82834, 0.239503, 1.78831),
    (-1.65421, 1.37384, None),  # 23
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
