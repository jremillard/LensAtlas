"""Camera lens, 9 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    14: (-1.0, -0.2853254),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.69309, 0.085974, 1.713),  # 1
    (0.99881, 0.450561, None),
    (-5.49747, 0.396119, 1.69895),
    (-2.24026, 0.14172, None),
    (0.93354, 0.067124, 1.78831),  # 5
    (0.63618, 0.320987, None),
    (1.06005, 0.318496, 1.744),
    (-0.79246, 0.245433, 1.60342),
    (1.77608, 0.070917, None),
    (-6.91419, 0.137889, 1.717),  # 10
    (-1.53242, 0.310259, None),
    (-0.65771, 0.049539, 1.80518),
    (97.41345, 0.03475, None),
    (-3.5711, 0.116893, 1.63854),
    (-0.78609, 0.008084, None),  # 15
    (-4.64307, 0.153137, 1.78831),
    (-0.9094, 1.3601, None),  # 17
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
