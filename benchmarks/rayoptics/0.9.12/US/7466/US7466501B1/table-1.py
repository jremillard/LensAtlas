"""Projection lens, 15 elements, 5.87 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-13.8381, 6.39762e-06, -2.75128e-09, 7.78082e-13, -4.06746e-17, -4.11126e-20, 9.20639e-24),
    2: (-0.73295, -2.76306e-05, 5.22676e-08, -4.86789e-11, 1.9575e-14, -1.71759e-18, -5.1999e-22),
    3: (0.1983, -1.33525e-05, 1.63135e-08, -9.34728e-12, 1.85417e-15, 2.43491e-19, 0.0),
    4: (0.959951, 2.79391e-05, -3.22396e-08, -5.58667e-12, 6.78597e-14, -2.82576e-17, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-44.5707, 5.0, 1.49),  # 1
    (31.3658, 7.3413, None),
    (57.2195, 5.0, 1.49),
    (67.5813, 14.3955, None),
    (-124.716, 3.0, 1.83),  # 5
    (28.9753, 14.7792, None),
    (-31.786, 3.9095, 1.7),
    (-42.8078, 0.2, None),
    (433.1714, 7.2839, 1.73),
    (-66.5743, 79.52, None),  # 10
    (34.2322, 3.4728, 1.85),
    (142.8329, 13.0682, None),
    (0.0, 1.2775, None),
    (-322.9126, 3.0042, 1.57),
    (-79.0336, 0.2, None),  # 15
    (74.522, 1.2, 1.8),
    (14.227207, 9.2353, 1.52),
    (-14.227206, 2.0, 1.81),
    (129.280835, 0.2, None),
    (26.103933, 11.2968, 1.5),  # 20
    (-14.820449, 2.0, 1.83),
    (-21.036314, 0.2, None),
    (-71.765942, 2.0, 1.83),
    (20.861134, 9.609, 1.5),
    (-63.689487, 0.6836, None),  # 25
    (47.619432, 7.1325, 1.81),
    (-67.432502, 26.2908, None),
    (0.0, 1.05, 1.51),
    (0.0, 1.1, None),  # 29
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
