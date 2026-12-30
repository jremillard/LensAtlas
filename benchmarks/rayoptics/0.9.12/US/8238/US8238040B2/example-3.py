"""Zoom lens, 17 elements, 27.2 to 143 mm, f/4.5 to 4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d26, d31
    1: (2.9, 24.0, 8.3, 38.559136),
    2: (16.0, 13.4, 2.0, 55.549601),
    3: (44.5, 1.2, 1.3, 70.788639),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 9.1059e-06, -2.4672e-08, 4.7444e-11, -3.4386e-14),
    13: (0.0, -4.3415e-06, -1.5425e-08, 8.5264e-12, -8.7463e-14),
    27: (-31.0, -2.0188e-05, -1.5778e-08, 4.1974e-11, -1.1273e-13),
}  # fmt: skip


def rows(d5, d13, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (157.2675, 2.0, 1.84666),  # 1
        (74.2018, 7.5, 1.59318),
        (-7189.0015, 0.1, None),
        (53.7391, 5.6, 1.755),
        (142.1986, d5, None),  # 5
        (153.0455, 1.2, 1.816),
        (14.4795, 8.0, None),
        (-25.2816, 1.0, 1.795),
        (-53.6682, 0.1, None),
        (52.4423, 4.2, 1.84666),  # 10
        (-32.7813, 0.5, None),
        (-26.1324, 1.0, 1.8061),
        (1638.3373, d13, None),
        (61.1384, 2.6, 1.755),
        (-388.3196, 1.4, None),  # 15
        (0.0, 0.5, None),
        (27.8231, 3.0, 1.84666),
        (16.9699, 6.6, 1.48749),
        (-58.9172, 0.1, None),
        (47.2598, 3.4, 1.59318),  # 20
        (-433.2258, 1.8, None),
        (-58.5928, 3.5, 1.85026),
        (-29.8351, 1.0, 1.755),
        (80.471, 3.0, None),
        (-131.0107, 1.0, 1.713),  # 25
        (-943.5177, d26, None),
        (-1253.2789, 5.7, 1.58913),
        (-21.8392, 0.1, None),
        (-40.9854, 4.0, 1.48749),
        (-28.2678, 2.0, 1.85026),  # 30
        (-73.88, d31, None),  # 31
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
