"""Zoom lens, 9 elements, 5 to 59.99 mm, f/2.88 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d7, d13, d14, d16, d19, d23
    1: (1.0, 23.697, 2.111, 8.655, 5.865, 1.739007),
    2: (14.797, 9.9, 1.0, 6.586, 9.045, 1.746306),
    3: (23.697, 1.0, 1.0, 10.966, 4.665, 1.734613),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.32083e-10, 6.04192e-14, -3.02923e-17, 0.0),
    15: (0.0, -0.00010271, 7.6575e-06, -8.0742e-07, 3.0263e-08),
    19: (0.0, 0.00012022, 2.4095e-06, -2.4794e-07, 7.0069e-09),
}  # fmt: skip


def rows(d7, d13, d14, d16, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (87.371, 1.4, 1.84666),  # 1
        (35.26612, 0.0, 1001.0),
        (35.26663, 1.0, None),
        (36.752, 6.0, 1.734),
        (-257.305, 0.15, None),  # 5
        (27.663, 3.6, 1.713),
        (78.857, d7, None),
        (58.825, 0.9, 1.83481),
        (8.6, 3.6, None),
        (-17.36, 0.9, 1.62041),  # 10
        (8.374, 0.5, None),
        (9.515, 2.5, 1.84666),
        (40.938, d13, None),
        (0.0, d14, None),
        (12.73, 2.5, 1.48749),  # 15
        (1199.045, d16, None),
        (13.05, 0.9, 1.84666),
        (6.755, 7.0, 1.6968),
        (-54.284, d19, None),
        (0.0, 2.0, 1.54771),  # 20
        (0.0, 1.0, None),
        (0.0, 1.0, 1.51633),
        (0.0, d23, None),  # 23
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
