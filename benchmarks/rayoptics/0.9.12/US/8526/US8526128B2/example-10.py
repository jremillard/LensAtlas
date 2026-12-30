"""Camera lens, 8 elements, 19 mm, f/2.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.95  # no value depends on it

POSITIONS = {  # object distance, d7, d15
    1: (1e10, 4.18, 16.3),
    2: (200.0, 3.66, 18.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.414, 7.104e-05, 8.861e-07, 2.716e-09, -7.117e-11, 2.029e-12),
    15: (0.0, 7.987e-05, -3.354e-07, 1.75e-08, -2.011e-10, 9.573e-13),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (20.04, 0.8, 1.6188),  # 1
        (9.52, 6.8, None),
        (-21.04, 1.0, 1.6727),
        (-64.44, 0.1, None),
        (30.67, 2.5, 1.816),  # 5
        (-40.21, 2.1, None),
        (0.0, d7, None),
        (22.42, 4.1, 1.883),
        (-13.96, 1.0, 1.6259),
        (26.17, 3.3, None),  # 10
        (-13.72, 0.9, 1.8081),
        (93.61, 2.6, 1.8348),
        (-19.29, 0.1, None),
        (-83.67, 2.0, 1.8061),
        (-26.05, d15, None),  # 15
        (0.0, 2.5, 1.5168),
        (0.0, 0.457075, None),  # 17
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
