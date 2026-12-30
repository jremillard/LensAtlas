"""Zoom lens, 5 elements, 28.54 to 54.96 mm, f/4.65 to 8.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (7.98702, 7.98199),
    2: (4.4769, 19.07382),
    3: (2.09682, 33.55542),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.00028977, -5.9615e-06, -8.2693e-08, 7.1913e-11),
    4: (0.0, 8.7209e-05, -3.9321e-06, 9.9717e-08, -4.0327e-11),
    8: (0.0, 0.00019347, 3.2239e-06, -1.063e-07, 1.5554e-10),
    9: (0.0, 8.6932e-06, 2.7178e-06, -1.1459e-07, -5.3802e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-188.7997, 1.0, 1.84666),  # 1
        (62.9436, 0.4308, None),
        (18.2226, 1.5, 1.58423),
        (17.5599, 3.4811, None),
        (56.4289, 2.8, 1.51633),  # 5
        (-9.0351, 1.0, None),
        (0.0, d7, None),
        (-21.0489, 1.7777, 1.49241),
        (-17.8258, 4.8812, None),
        (-7.5554, 1.2, 1.741),  # 10
        (-20.2518, d11, None),  # 11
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
