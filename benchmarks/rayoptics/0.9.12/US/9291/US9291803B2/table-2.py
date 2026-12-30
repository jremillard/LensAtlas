"""Zoom lens, 11 elements, 2.57 to 63.23 mm, f/1.85 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.13  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18, d21
    1: (0.72, 24.3, 11.06, 4.27, 4.45),
    2: (14.5, 10.52, 1.7, 8.41, 9.67),
    3: (23.69, 1.33, 2.35, 10.61, 6.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (15.2152, -0.000263889, 2.74803e-06, 5.16564e-08, -4.81128e-09),
    13: (1.07717, 3.01455e-05, -1.12904e-06, -1.899e-08, 0.0),
    14: (-92190400.0, 0.000304795, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (64.949, 1.1, 1.85478),  # 1
        (23.385, 4.01, 1.59522),
        (-309.884, 0.13, None),
        (24.302, 2.34, 1.883),
        (85.758, d5, None),  # 5
        (843.739, 0.45, 2.001),
        (5.509, 2.8, None),
        (-9.28, 0.6, 1.85135),
        (35.265, 0.32, None),
        (27.948, 1.79, 1.95906),  # 10
        (-15.904, d11, None),
        (0.0, d12, None),
        (14.883, 1.79, 1.6935),
        (-7872.868, 1.7, None),
        (17.4, 3.73, 1.43875),  # 15
        (-12.1, 0.12, None),
        (18.586, 0.6, 2.001),
        (8.307, d18, None),
        (11.724, 5.05, 1.497),
        (-10.828, 0.6, 1.85478),  # 20
        (-19.206, d21, None),
        (0.0, 1.78, 1.51633),
        (0.0, 1.33, None),  # 23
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
