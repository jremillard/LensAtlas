"""Zoom lens, 17 elements, 16.48 to 33.95 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d17, d22, d28, d30
    1: (26.758, 2.0, 6.93, 3.85, 18.059947),
    2: (8.756, 5.495, 3.434, 17.737, 18.053602),
    3: (0.5, 7.43, 1.5, 32.161, 18.061048),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -1.65798e-06, 2.891887e-09, -2.10545e-12, 1.01969e-15),
    2: (-0.8479, -3.98735e-06, 1.20818e-08, -2.5096e-11, 4.32957e-14),
    9: (0.0, -5.15908e-06, 1.64281e-09, 0.0, 0.0),
    21: (0.8927, -3.3532e-07, -5.17749e-08, 8.91765e-10, -5.73216e-12),
    25: (0.0, 1.10647e-05, 2.12638e-08, -1.45298e-10, 1.80548e-13),
    29: (0.0, 9.5472e-06, -3.28939e-08, 9.31216e-11, -9.94866e-14),
    30: (0.0, 1.57892e-05, -4.68421e-08, 1.10504e-10, -1.06766e-13),
}  # fmt: skip


def rows(d8, d17, d22, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (89.63662, 2.0, 1.8208),  # 1
        (19.03463, 6.4, None),
        (59.00594, 2.0, 1.90043),
        (25.04291, 12.879, None),
        (-34.42001, 2.0, 1.49782),  # 5
        (-220.10809, 0.15, None),
        (110.12188, 5.234, 2.001),
        (-94.03704, d8, None),
        (34.70954, 8.195, 1.58313),
        (-22.32702, 1.5, 1.64013),  # 10
        (-56.97811, 0.15, None),
        (143.57014, 1.5, 1.51742),
        (29.47978, 7.532, None),
        (25.69484, 1.5, 1.79504),
        (18.3164, 7.768, 1.48749),  # 15
        (-37.27717, 1.5, 1.73708),
        (-69.75583, d17, None),
        (0.0, 4.0, None),
        (-172.99604, 1.5, 1.744),
        (25.25276, 3.145, 1.80244),  # 20
        (65.66381, 1.0, None),
        (0.0, d22, None),
        (28.13736, 7.994, 1.49782),
        (-39.84408, 1.5, 1.88202),
        (-55.75469, 0.15, None),  # 25
        (79.86144, 1.5, 1.90043),
        (18.03173, 8.303, 1.49782),
        (109.39627, d28, None),
        (-135.0, 5.201, 1.7725),
        (-43.87168, d30, None),  # 30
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
