"""Zoom lens, 7 elements, 6.4 to 18.29 mm, f/2.9 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d12, d14, d16
    1: (19.56, 7.37, 3.97, 2.207689),
    2: (10.09, 10.65, 4.95, 2.208953),
    3: (3.2, 25.23, 1.5, 2.2146),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (-0.8660678, -6.9523667e-06, 3.1585577e-05, 1.60755606e-06, -2.9698102e-07, 4.3914816e-08, 6.4334222e-10, -2.7405864e-11, -3.1412951e-14, 1.4716479e-13, 7.4868518e-15, 2.0861276e-14, 1.0080857e-15, -1.4762122e-17, 1.6438321e-19),
    4: (-0.7319288, -0.00014097588, 6.8988909e-05, -2.2813278e-05, 1.4461845e-06, 2.8702253e-09, -1.9739497e-09, -1.4265844e-09, -2.9893567e-11, -2.1338395e-12, -4.1157696e-14, -7.2703527e-14, -7.712775e-16, -3.773275e-18, 8.1256719e-19),
    11: (-0.4535235, 0.00013816145, -0.00068666164, 3.1258337e-05, 8.2172324e-06, 8.4793344e-06, 4.814004e-08, -1.3067032e-07, -3.4126437e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.5573423, 9.5976726e-05, 0.00039916535, -0.00010681592, 3.5139857e-05, 9.2888599e-06, 4.4093743e-09, -2.2195194e-07, -6.8584761e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (29.5268, 1.5, 1.83481),  # 1
        (9.2908, 1.68, None),
        (12.5839, 1.45, 1.80348),
        (6.8771, 3.46, None),
        (12.4339, 3.3, 1.92286),  # 5
        (21.0432, d6, None),
        (0.0, 0.5, None),
        (8.8351, 4.94, 1.804),
        (-22.8099, 0.67, 1.92286),
        (22.8099, 1.0, None),  # 10
        (-13.8699, 2.1, 1.5176),
        (-9.54052, d12, None),
        (21.1457, 2.19, 1.48749),
        (-469.053, d14, None),
        (0.0, 1.11, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
