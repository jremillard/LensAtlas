"""Zoom lens, 12 elements, 29.1 to 131.497 mm, f/4.49 to 12.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d17, d22
    1: (2.0, 3.1451, 9.0377, 7.800169),
    2: (12.0749, 2.7777, 4.6757, 28.153079),
    3: (15.1093, 0.77, 2.2023, 72.899647),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 2.2732e-05, -4.7938e-07, 5.3188e-09, -2.1765e-11),
    6: (0.0, 1.177e-05, -2.8462e-07, 2.4782e-09, -2.7855e-12),
    14: (0.0, -0.00020616, -1.6151e-06, -1.8509e-07, 4.2047e-09),
    17: (0.0, 0.00037747, 2.447e-06, 2.0211e-07, -1.1586e-09),
    18: (0.0, 0.00033814, 1.6817e-06, -3.1906e-08, 2.6054e-10),
    21: (0.0, -0.00010182, -1.0148e-06, 3.2467e-09, 1.3932e-11),
}  # fmt: skip


def rows(d7, d12, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (2767.1061, 1.55, 1.497),  # 1
        (-32.3862, 0.1, None),
        (-39.8529, 0.65, 1.81612),
        (28.486, 1.55, 1.80518),
        (128.7841, 0.1, None),  # 5
        (16.7685, 1.7154, 1.788),
        (38.4608, d7, None),
        (-17.58, 1.0, 1.801),
        (10.3362, 0.2806, None),
        (12.209, 1.7694, 1.7847),  # 10
        (-29.6855, 0.9862, None),
        (0.0, d12, None),
        (11.0341, 2.3016, 1.48749),
        (-124.0422, 0.4144, None),
        (-169000.0, 1.0, 1.80518),  # 15
        (12.0966, 2.634, 1.58267),
        (-14.0589, d17, None),
        (-9.4504, 1.0, 1.6968),
        (-14.5398, 3.162, 1.84666),
        (-10.3182, 0.3737, None),  # 20
        (-11.3431, 1.2, 1.741),
        (152.4572, d22, None),  # 22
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
