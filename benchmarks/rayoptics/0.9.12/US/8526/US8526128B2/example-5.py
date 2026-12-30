"""Camera lens, 9 elements, 18.3 mm, f/2.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.91  # no value depends on it

POSITIONS = {  # object distance, d8, d17
    1: (1e10, 3.44, 12.38),
    2: (200.0, 3.14, 14.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (0.0, -9.824e-05, -2.028e-07, -1.981e-09, 2.483e-12, -1.441e-13),
}  # fmt: skip


def rows(d8, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (19.77, 0.9, 1.618),  # 1
        (8.6, 5.6, None),
        (-20.41, 0.8, 1.497),
        (-150.02, 0.1, None),
        (17.79, 2.9, 1.883),  # 5
        (-19.19, 0.8, 1.9229),
        (-58.99, 2.1, None),
        (0.0, d8, None),
        (21.71, 3.0, 1.883),
        (-13.58, 0.8, 1.5814),  # 10
        (19.03, 4.1, None),
        (-8.05, 0.8, 1.9229),
        (-22.78, 0.1, None),
        (247.87, 4.0, 1.816),
        (-13.61, 0.1, None),  # 15
        (-43.62, 1.9, 1.8513),
        (-29.2, d17, None),
        (0.0, 2.5, 1.5168),
        (0.0, 0.48729, None),  # 19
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
