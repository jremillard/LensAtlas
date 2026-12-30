"""Camera lens, 7 elements, 17.1 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.81  # no value depends on it

POSITIONS = {  # object distance, d11, d13
    1: (1e10, 1.41, 15.34),
    2: (154.93, 9.88, 6.87),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.149, -4.30218e-07, -1.9107e-09, -1.12997e-08),
    2: (0.0, -1.09661e-07, 1.92319e-06, -1.45954e-07),
    10: (-0.009, -3.20893e-05, 2.74308e-08, 3.01212e-11),
    11: (-0.007, 6.07754e-06, -3.48783e-08, 6.28869e-10),
}  # fmt: skip


def rows(d11, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (29.856, 0.95, 1.53071),  # 1
        (7.695, 1.38, None),
        (25.972, 2.51, 1.834),
        (-23.01, 0.69, 1.48749),
        (87.649, 1.82, None),  # 5
        (0.0, 4.13, None),
        (-10.936, 0.88, 1.75211),
        (37.206, 5.07, 1.741),
        (-10.225, 0.12, None),
        (32.122, 3.65, 1.53071),  # 10
        (-28.137, d11, None),
        (-192.861, 1.0, 1.74077),
        (308.172, d13, None),
        (0.0, 4.05, 1.51633),
        (0.0, 2.07, None),  # 15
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
