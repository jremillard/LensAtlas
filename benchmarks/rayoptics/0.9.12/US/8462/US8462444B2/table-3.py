"""Zoom lens, 9 elements, 20.62 to 48.52 mm, f/3.57 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.93  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d14, d18
    1: (1e10, 16.8337, 2.48847, 5.02005, 20.78755),
    2: (1e10, 7.30837, 3.95412, 3.5544, 29.56902),
    3: (1e10, 1.29865, 6.00847, 1.50005, 42.47601),
    4: (190.0, 19.61625, 2.48847, 5.02005, 20.78755),
    5: (190.0, 10.09092, 3.95412, 3.5544, 29.56902),
    6: (190.0, 4.0812, 6.00847, 1.50005, 42.47601),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -2.68622e-06, 1.24533e-08, -4.00652e-10),
    16: (0.0, 9.85382e-05, 2.1736e-07, 2.88136e-09),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (47.872, 1.2, 1.7433),  # 1
        (13.278, 5.69, None),
        (-76.899, 1.2, 1.5247),
        (41.986, 0.41, None),
        (25.238, 2.4, 1.92286),  # 5
        (50.466, d6, None),
        (20.2, 2.48, 1.48749),
        (-44.102, 1.1, None),
        (0.0, 0.51, None),
        (16.097, 3.72, 1.63854),  # 10
        (-71.172, 1.2, 1.84666),
        (29.017, d12, None),
        (-42.241, 0.7, 1.497),
        (53.851, d14, None),
        (28.689, 3.5, 1.5247),  # 15
        (-25.156, 1.49, None),
        (-19.952, 1.1, 1.58913),
        (-72.065, d18, None),
        (0.0, 2.0, 1.5168),
        (0.0, 1.0, None),  # 20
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
