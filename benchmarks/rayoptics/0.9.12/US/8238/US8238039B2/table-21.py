"""Zoom lens, 18 elements, 18.5 to 105 mm, f/3.5 to 5.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d25, d32
    1: (2.11, 27.055, 6.97, 38.035992),
    2: (30.024, 6.33, 2.042, 69.243707),
    3: (40.623, 1.8, 1.45, 81.98754),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.6187e-05, -2.5887e-08, 6.8033e-12, 2.6969e-13),
    21: (6.3084, 2.9925e-05, 6.0989e-08, 4.0193e-10, 0.0),
    26: (-187.0392, -2.6128e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d25, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (143.214, 2.0, 1.84666),  # 1
        (71.6646, 6.4275, 1.48749),
        (-618.5043, 0.1, None),
        (53.9791, 5.066, 1.658441),
        (181.7249, d5, None),  # 5
        (128.7548, 0.15, 1.55389),
        (82.3773, 1.2, 1.804),
        (14.3017, 7.0936, None),
        (-30.1601, 1.0, 1.804398),
        (50.9493, 0.1, None),  # 10
        (35.0, 4.1886, 1.84666),
        (-33.099, 1.234, None),
        (-19.806, 1.0, 1.788),
        (-41.079, d14, None),
        (0.0, 0.5, None),  # 15
        (44.3882, 2.7436, 1.516798),
        (-35.2063, 0.1, None),
        (28.1737, 3.3532, 1.497),
        (-29.103, 1.0, 1.85026),
        (-132.3158, 3.0, None),  # 20
        (-34.888, 0.1, 1.55389),
        (-35.1681, 1.0, 1.5168),
        (30.9424, 1.6084, 1.84666),
        (44.7542, 1.5, None),
        (0.0, d25, None),  # 25
        (225.3925, 3.2, 1.51612),
        (-32.3199, 0.5, None),
        (90.0, 2.9457, 1.563839),
        (-51.4023, 1.3, 1.85026),
        (60.8086, 1.3435, None),  # 30
        (-282.7585, 3.6108, 1.48749),
        (-25.0, d32, None),  # 32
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
