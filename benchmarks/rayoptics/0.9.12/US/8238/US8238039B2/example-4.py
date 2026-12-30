"""Zoom lens, 18 elements, 18.5 to 105 mm, f/3.51 to 5.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.92  # no value depends on it

POSITIONS = {  # d5, d14, d25, d32
    1: (2.113, 26.546, 6.95, 38.049872),
    2: (31.473, 6.189, 2.036, 69.579191),
    3: (42.677, 1.8, 1.45, 82.341865),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.5237e-05, -2.254e-08, 5.163e-12, 2.2529e-13),
    21: (7.6305, 3.2618e-05, 6.913e-08, 6.9231e-10, 0.0),
    26: (-184.0712, -2.5881e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d25, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (141.6433, 2.0, 1.84666),  # 1
        (72.6601, 6.3104, 1.48749),
        (-931.1892, 0.1, None),
        (56.0747, 4.9593, 1.658441),
        (191.8276, d5, None),  # 5
        (114.9754, 0.15, 1.55389),
        (73.7929, 1.2, 1.804),
        (14.5527, 7.7748, None),
        (-30.0224, 1.0, 1.804398),
        (47.7644, 0.1, None),  # 10
        (35.0, 4.2146, 1.84666),
        (-32.953, 1.1617, None),
        (-19.9264, 1.0, 1.788),
        (-42.0535, d14, None),
        (0.0, 0.5, None),  # 15
        (44.6991, 2.7606, 1.516798),
        (-34.8394, 0.1, None),
        (28.4488, 3.3997, 1.497),
        (-28.2321, 1.0, 1.85026),
        (-119.4787, 3.0, None),  # 20
        (-35.4985, 0.1, 1.55389),
        (-35.758, 1.0, 1.5168),
        (29.9881, 1.6238, 1.84666),
        (43.5041, 1.5, None),
        (0.0, d25, None),  # 25
        (232.2663, 3.2, 1.51612),
        (-32.1872, 0.5, None),
        (90.0, 2.9876, 1.563839),
        (-49.4149, 1.3, 1.85026),
        (60.9686, 1.3389, None),  # 30
        (-285.1808, 3.6098, 1.48749),
        (-25.0178, d32, None),  # 32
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
