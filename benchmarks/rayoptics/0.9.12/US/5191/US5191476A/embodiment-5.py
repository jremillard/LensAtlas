"""Zoom lens, 15 elements, 35.999 to 102 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d19, d27
    1: (2.3114, 19.3842, 14.2317, 42.961505),
    2: (17.35, 12.8622, 8.3758, 51.868241),
    3: (30.7561, 6.7919, 5.3811, 57.838484),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -4.224e-06, -3.2e-09, -7.919e-11, -1.09e-15),
    26: (0.0, -6.862e-06, 1.044e-08, -3.762e-11, 1.42e-13),
}  # fmt: skip


def rows(d5, d14, d19, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (155.449, 2.5, 1.86074),  # 1
        (74.499, 10.0, 1.5168),
        (-259.546, 0.1, None),
        (46.543, 8.5, 1.56384),
        (145.855, d5, None),  # 5
        (325.539, 2.0, 1.6968),
        (21.769, 4.7, None),
        (86.499, 3.3, 1.6727),
        (159.011, 1.8, None),
        (-55.728, 1.8, 1.84042),  # 10
        (42.756, 1.0, None),
        (34.832, 8.0, 1.73038),
        (-17.01, 1.8, 1.90265),
        (1289.022, d14, None),
        (150.079, 4.0, 1.4645),  # 15
        (-121.431, 0.2, None),
        (45.18, 12.0, 1.51823),
        (-26.375, 2.0, 1.86074),
        (-62.148, d19, None),
        (44.264, 7.5, 1.79631),  # 20
        (-82.574, 0.1, None),
        (35.948, 3.8, 1.56384),
        (94.333, 3.3, None),
        (-53.118, 2.0, 1.80384),
        (28.578, 4.0, None),  # 25
        (-202.206, 4.5, 1.51823),
        (-42.134, d27, None),  # 27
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
