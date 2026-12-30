"""Camera lens, 8 elements, 18.3 mm, f/2.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.91  # no value depends on it

POSITIONS = {  # object distance, d8, d15
    1: (1e10, 5.58, 14.26),
    2: (200.0, 5.06, 15.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-5.163, 0.000199, -3.715e-06, 5.008e-08, -3.466e-10, 1.083e-12, 0.0, 0.0, 0.0),
    2: (0.188, 0.0001317, -5.317e-06, 6.213e-08, -6.522e-10, 1.333e-12, 1.496e-13, -3.28e-15, 1.898e-17),
    15: (0.4582, 0.0001119, 2.677e-07, 6.947e-09, -9.656e-11, 4.708e-13, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (23.77, 1.1, 1.5163),  # 1
        (9.53, 4.9, None),
        (32.35, 1.7, 1.883),
        (133.8, 1.7, None),
        (-17.05, 0.9, 1.62),  # 5
        (17.77, 3.0, 1.883),
        (-29.7, 2.2, None),
        (0.0, d8, None),
        (22.92, 4.2, 1.883),
        (-11.87, 0.8, 1.6727),  # 10
        (30.47, 2.9, None),
        (-15.38, 0.8, 1.8467),
        (-129.05, 0.1, None),
        (72.46, 3.8, 1.8014),
        (-16.82, d15, None),  # 15
        (0.0, 2.5, 1.5168),
        (0.0, 0.479174, None),  # 17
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
