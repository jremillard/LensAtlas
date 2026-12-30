"""Camera lens, 10 elements, 18.3 mm, f/2.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.92  # no value depends on it

POSITIONS = {  # object distance, d10, d18
    1: (1e10, 4.97, 14.95),
    2: (200.0, 4.86, 16.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.2533, -2.254e-05, 4.226e-07, -1.066e-08, 6.961e-11),
    18: (-24.622, -8.962e-05, 1.92e-06, -1.294e-08, 4.865e-11),
}  # fmt: skip


def rows(d10, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (32.81, 1.0, 1.4875),  # 1
        (8.59, 3.2, None),
        (25.44, 1.5, 1.6259),
        (36.81, 0.1, None),
        (21.62, 1.5, 1.5174),  # 5
        (59.19, 1.4, None),
        (-20.2, 0.9, 1.6398),
        (16.33, 2.6, 1.883),
        (-30.6, 2.2, None),
        (0.0, d10, None),  # 10
        (23.0, 4.0, 1.883),
        (-15.98, 0.8, 1.6129),
        (32.12, 2.6, None),
        (-20.8, 0.8, 1.8467),
        (31.58, 3.4, 1.8348),  # 15
        (-28.0, 0.1, None),
        (-75.33, 2.0, 1.854),
        (-26.27, d18, None),
        (0.0, 2.5, 1.5168),
        (0.0, 0.510334, None),  # 20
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
