"""Camera lens, 8 elements, 12.287 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.6  # no value depends on it

POSITIONS = {  # object distance, d15, d17
    1: (1e10, 2.1283, 15.903184),
    2: (152.1, 0.81692, 17.214584),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -0.00023503, -5.0402e-06, 4.6076e-08, -1.8927e-09, 0.0),
    14: (0.0, -7.6376e-05, 2.4694e-06, -7.1225e-09, 0.0, 0.0),
    15: (0.0, 5.5064e-05, 2.7701e-06, -1.3255e-08, 6.3187e-10, -5.5319e-12),
}  # fmt: skip


def rows(d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (18.991, 1.3, 1.741),  # 1
        (8.7, 2.813, None),
        (15.201, 1.5, 1.497),
        (7.248, 2.82, None),
        (12.268, 2.842, 1.90366),  # 5
        (105.059, 2.275, None),
        (-18.65, 1.64, 1.48749),
        (-11.455, 1.263, None),
        (0.0, 2.207, None),
        (-6.945, 0.7, 1.84666),  # 10
        (-59.552, 0.1, None),
        (109.913, 4.256, 1.72916),
        (-9.978, 0.1, None),
        (-22.042, 2.25, 1.53113),
        (-12.471, d15, None),  # 15
        (24.893, 3.806, 1.53113),
        (-137.292, d17, None),  # 17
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
