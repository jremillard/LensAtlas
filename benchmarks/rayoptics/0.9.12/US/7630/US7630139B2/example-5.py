"""Zoom lens, 13 elements, 4.743 to 32.255 mm, f/3.5 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d12, d15, d23, d25, d27
    1: (13.5791, 0.5649, 8.9628, 0.7341, 10.6326, 0.496952),
    2: (4.5571, 12.7541, 5.7956, 2.6617, 8.7051, 0.495675),
    3: (1.33, 20.7767, 1.0, 8.8286, 2.5382, 0.489131),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00010539, -8.5696e-07, 6.5791e-09, -6.0994e-11),
    21: (0.0, 0.00097219, 1.612e-05, 4.4945e-07, 6.315e-08),
    24: (0.0, 0.00013588, -1.1496e-05, 5.2546e-07, -1.1494e-08),
}  # fmt: skip


def rows(d7, d12, d15, d23, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (-7449.149, 0.7, 1.81474),  # 1
        (11.474, 2.89, None),
        (0.0, 13.95, 1.90366),
        (0.0, 0.1, None),
        (20.568, 1.23, 1.92286),  # 5
        (44.48, 0.6, 1.697),
        (15.893, d7, None),
        (64.918, 0.6, 1.84666),
        (14.063, 2.52, 1.72916),
        (-47.981, 0.1, None),  # 10
        (16.575, 2.09, 1.72916),
        (-122.416, d12, None),
        (-17.657, 0.6, 1.83481),
        (5.449, 1.0, 1.92286),
        (11.512, d15, None),  # 15
        (0.0, 0.5, None),
        (6.85, 1.9, 1.65844),
        (166.553, 2.6, None),
        (17.304, 2.15, 1.497),
        (-6.595, 0.6, 1.80486),  # 20
        (-16.486, 1.05, None),
        (-10.589, 0.7, 1.90366),
        (45.686, d23, None),
        (55.258, 2.14, 1.53048),
        (-9.812, d25, None),  # 25
        (0.0, 0.5, 1.5168),
        (0.0, d27, None),  # 27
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
