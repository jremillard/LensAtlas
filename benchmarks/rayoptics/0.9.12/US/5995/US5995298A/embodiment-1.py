"""Zoom lens, 3 elements, 29.84 to 54.139 mm, f/5.75 to 10.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6
    1: (14.878, 9.75639),
    2: (11.465, 19.534294),
    3: (7.986, 37.617302),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (13.692, -0.00021027, 1.3823e-09, -4.007e-15, -1.1121e-19),
    3: (-0.10165, -5.1857e-06, 1.314e-08, 8.8089e-13, 0.0),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 6: radius (0 is flat), thickness, index."""
    return [
        (-17.716, 1.95, 1.58364),  # 1
        (-333.515, 0.97, None),
        (65.557, 3.53, 1.49023),
        (-7.544, d4, None),
        (-11.676, 2.38, 1.49023),  # 5
        (318.791, d6, None),  # 6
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
