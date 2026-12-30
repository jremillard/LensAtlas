"""Camera lens, 8 elements, 18.3 mm, f/2.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.91  # no value depends on it

POSITIONS = {  # object distance, d7, d15
    1: (1e10, 3.93, 15.9),
    2: (200.0, 3.41, 17.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (3.782, 0.0002119, -3.985e-06, 3.189e-08, -1.666e-10, 0.0, 0.0, 0.0),
    2: (0.235, 0.0002716, -2.065e-06, -3.073e-08, 8.787e-10, -9.428e-12, 0.0, 0.0),
    14: (0.0, -9.174e-05, 9.423e-08, -1.11e-08, 1.83e-10, -3.459e-12, 3.667e-14, -1.729e-16),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (22.74, 1.2, 1.5891),  # 1
        (9.52, 6.0, None),
        (-23.31, 1.0, 1.738),
        (-240.38, 0.1, None),
        (25.75, 3.9, 1.8348),  # 5
        (-36.68, 2.1, None),
        (0.0, d7, None),
        (21.88, 4.0, 1.8348),
        (-12.24, 1.0, 1.5927),
        (25.79, 3.2, None),  # 10
        (-12.03, 0.9, 1.8081),
        (-226.3, 2.3, 1.8348),
        (-16.65, 0.1, None),
        (-61.77, 2.2, 1.8014),
        (-22.31, d15, None),  # 15
        (0.0, 2.5, 1.5168),
        (0.0, 0.51975, None),  # 17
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
