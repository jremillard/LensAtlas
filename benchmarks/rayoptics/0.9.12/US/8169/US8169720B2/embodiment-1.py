"""Wide-angle lens with rear focus, 5 elements, 14.24 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.7  # no value depends on it

POSITIONS = {  # object distance, d5, d10
    1: (1e10, 6.597, 20.595),
    2: (99.96, 4.698, 22.494),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.476e-05, -2.036e-07, 3.424e-10, 4.97e-13),
    2: (-0.25, -1.42e-05, -4.501e-08, -5.898e-09, 0.0),
    9: (0.0, -6.116e-05, 2.004e-07, 1.078e-09, -4.946e-12),
    10: (0.0, 6.755e-05, 6.377e-09, 2.166e-09, 5.787e-12),
}  # fmt: skip


def rows(d5, d10):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (56.461, 1.8, 1.6935),  # 1
        (10.312, 13.93, None),
        (28.238, 4.95, 1.883),
        (-100.246, 7.368, None),
        (0.0, d5, None),  # 5
        (-14.73, 1.5, 1.71736),
        (32.457, 3.65, 1.72916),
        (-32.457, 0.1, None),
        (29.375, 5.3, 1.497),
        (-13.494, d10, None),  # 10
        (0.0, 1.95, 1.5168),
        (0.0, 1.4, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.1, None),  # 14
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m"] = magnification(lens)
print(json.dumps(out))
