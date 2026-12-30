"""Camera lens, 8 elements, 18.3 mm, f/2.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.91  # no value depends on it

POSITIONS = {  # object distance, d7, d15
    1: (1e10, 3.81, 15.9),
    2: (200.0, 3.41, 17.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 6.848e-05, -1.392e-06, 1.123e-08, -4.372e-11, 6.571e-14),
    2: (-0.118, 7.334e-05, 5.982e-08, -3.967e-08, 5.909e-10, -3.021e-12),
    15: (0.0, 8.333e-05, -3.402e-07, 1.633e-08, -1.82e-10, 8.154e-13),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (30.65, 1.2, 1.5163),  # 1
        (9.52, 6.7, None),
        (0.0, 1.0, 1.74),
        (41.99, 0.7, None),
        (18.53, 2.5, 1.8348),  # 5
        (-721.82, 2.2, None),
        (0.0, d7, None),
        (22.29, 3.9, 1.8348),
        (-12.82, 1.0, 1.6034),
        (31.75, 3.3, None),  # 10
        (-11.5, 0.9, 1.8081),
        (1396.54, 2.5, 1.8348),
        (-17.07, 0.1, None),
        (-120.59, 2.2, 1.8014),
        (-25.01, d15, None),  # 15
        (0.0, 2.5, 1.5168),
        (0.0, 0.415285, None),  # 17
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
