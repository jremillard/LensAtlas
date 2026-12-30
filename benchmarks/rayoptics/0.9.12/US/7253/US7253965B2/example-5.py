"""Zoom lens, 16 elements, 18.2 to 195 mm, f/3.51 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.91  # no value depends on it

POSITIONS = {  # d5, d14, d24, d29
    1: (1.9, 35.73783, 5.34049, 38.999136),
    2: (38.09445, 12.72608, 2.10378, 69.38352),
    3: (66.25425, 2.0, 1.16996, 80.552785),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-98.0, 1.2581e-05, -4.4688e-08, 1.5674e-10, -2.7347e-13),
    25: (7.1667, -4.8119e-05, -6.1562e-08, -7.5557e-10, 0.0),
    26: (-2.1745, -8.7558e-06, -4.634e-08, -2.854e-10, -6.9848e-13),
}  # fmt: skip


def rows(d5, d14, d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (151.7612, 2.0, 1.811176),  # 1
        (64.9395, 9.1, 1.49782),
        (-357.5769, 0.1, None),
        (58.7451, 6.5, 1.49782),
        (363.3747, d5, None),  # 5
        (-807.3947, 0.2, 1.55389),
        (200.0, 1.2, 1.816),
        (16.0238, 6.2506, None),
        (-44.9207, 1.0, 1.816),
        (43.2189, 0.2, None),  # 10
        (33.5585, 5.0, 1.84666),
        (-51.1115, 0.9618, None),
        (-31.3843, 1.0, 1.816),
        (-63.4876, d14, None),
        (0.0, 0.5, None),  # 15
        (24.2877, 2.952, 1.48749),
        (-134.1944, 3.2655, None),
        (20.8964, 5.0469, 1.49782),
        (-32.6565, 1.4, 1.85026),
        (100.9912, 2.6002, None),  # 20
        (-49.6482, 1.8194, 1.84666),
        (-24.7427, 0.5962, None),
        (-27.4165, 1.4, 1.816),
        (109.2337, d24, None),
        (42.6596, 4.1922, 1.583129),  # 25
        (-22.8314, 0.2, None),
        (-66.0651, 1.3369, 1.516798),
        (-46.6922, 1.4, 1.6668),
        (130.6179, d29, None),  # 29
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
