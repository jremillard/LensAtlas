"""Fast two-group zoom lens for day and night cameras, 2.83-13.38 mm, f/1.36, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.14  # no value depends on it

POSITIONS = {  # d8, d17
    1: (34.37, 3.6),
    2: (3.64, 17.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.22504, 8.3148e-05, 2.4138e-07, 1.089e-08, -3.0507e-10),
    10: (0.7079, 0.00031979, -1.7342e-06, 5.0208e-08, -1.0097e-09),
}  # fmt: skip


def rows(d8, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (24.57, 1.0, 1.7725),  # 1
        (9.5, 1.96, None),
        (12.76, 0.9, 1.78589),
        (7.73, 4.88, None),
        (-26.56, 0.9, 1.7725),  # 5
        (24.56, 0.36, None),
        (17.36, 2.59, 1.84665),
        (427.9, d8, None),
        (10.26, 3.76, 1.56872),
        (-30.07, 0.1, None),  # 10
        (18.31, 0.8, 1.80609),
        (6.57, 5.81, 1.56907),
        (-14.34, 0.1, None),
        (11.63, 0.8, 1.80609),
        (6.93, 2.0, None),  # 15
        (0.0, 5.0, 1.5168),
        (0.0, d17, None),  # 17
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
