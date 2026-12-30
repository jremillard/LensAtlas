"""Zoom lens, 30 elements, 8 to 880 mm, f/1.75 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 32
EPD = 0.4  # no value depends on it

POSITIONS = {  # d12, d22, d24, d31
    1: (3.23, 301.38, 1.0, 2.86),
    2: (140.18, 116.93, 21.42, 29.94),
    3: (193.44, 1.99, 0.94, 112.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    13: (0.0, 1.93552e-06, 2.71951e-10, 1.43741e-12, -9.41523e-15, 3.66596e-17, -6.65258e-20, 4.41119e-23),
    24: (0.0, 2.1546e-07, -2.38101e-10, 3.90092e-13, -4.30985e-16, 3.07209e-19, -1.24454e-22, 2.12567e-26),
    27: (0.0, -1.2962e-07, -3.43744e-10, 5.49813e-13, -6.65398e-16, 5.02957e-19, -2.10978e-22, 3.72025e-26),
}  # fmt: skip


def rows(d12, d22, d24, d31):
    """Surfaces 1 to 58: radius (0 is flat), thickness, index."""
    return [
        (-1769.73128, 6.0, 1.83481),  # 1
        (360.7073, 1.8, None),
        (369.83424, 21.25139, 1.43387),
        (-1844.10909, 0.2, None),
        (796.87239, 14.54934, 1.43387),  # 5
        (-877.45999, 24.80412, None),
        (426.98414, 17.38293, 1.43387),
        (-1566.10718, 0.25, None),
        (263.88248, 19.53397, 1.43387),
        (4230.52574, 1.48244, None),  # 10
        (189.20654, 15.72153, 1.43875),
        (424.70686, d12, None),
        (-769.11777, 2.8, 2.001),
        (84.00418, 4.6, None),
        (-96.31054, 1.7, 2.001),  # 15
        (46.27765, 6.0762, None),
        (-95.29052, 1.72, 1.90366),
        (-195.33527, 4.65, 1.89286),
        (-326.83508, 0.12, None),
        (144.03658, 9.69, 1.89286),  # 20
        (-39.05626, 1.7, 1.816),
        (-290.11156, d22, None),
        (383.15555, 10.2, 1.496999),
        (-127.84521, d24, None),
        (74.25964, 15.0, 1.437),  # 25
        (-401.54847, 0.12, None),
        (512.76931, 5.7, 1.437),
        (-318.3016, 0.12, None),
        (81.86998, 2.02, 1.8),
        (43.28238, 17.0, 1.437),  # 30
        (263.90821, d31, None),
        (0.0, 5.21, None),
        (-85.48397, 1.5, 1.772499),
        (31.96296, 0.12, None),
        (33.16605, 3.99, 1.805181),  # 35
        (522.69489, 3.03, None),
        (-38.75963, 1.5, 1.48749),
        (-51.25593, 6.31, None),
        (-119.7638, 1.8, 1.804),
        (79.048, 4.85, 1.805181),  # 40
        (305.60641, 1.68, None),
        (-52.55966, 3.5, 1.882997),
        (93.37803, 9.79, 1.54072),
        (-31.51883, 0.12, None),
        (37.74237, 14.27, 1.834807),  # 45
        (39.97623, 7.92, None),
        (1676.5876, 6.38, 1.729157),
        (-58.7491, 0.12, None),
        (-519.67153, 5.5, 1.95375),
        (30.8122, 1.21, None),  # 50
        (34.0491, 14.88, 1.568832),
        (-96.3805, 0.15, None),
        (42.88678, 5.79, 1.48749),
        (-39.25661, 3.47, 1.95375),
        (-57.69934, 1.25, None),  # 55
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 13.65, None),  # 58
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
