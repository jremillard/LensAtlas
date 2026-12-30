"""Zoom lens, 10 elements, 30.801 to 78.509 mm, f/4.1 to 10.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (12.1095, 4.200633),
    2: (5.3986, 22.25231),
    3: (1.4901, 49.040598),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -5.153e-06, 8.831e-08, -5.498e-10, 8.733e-13),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (19.531, 2.3, 1.6968),  # 1
        (31.351, 2.5, None),
        (-24.151, 1.6, 1.80411),
        (69.66, 2.0, None),
        (180.336, 1.1, 1.78797),  # 5
        (10.019, 4.1, 1.65844),
        (-38.949, 0.2, None),
        (21.184, 4.0, 1.51454),
        (-10.439, 1.1, 1.79504),
        (-15.939, 2.65, None),  # 10
        (0.0, 1.2, 1.72825),
        (-95.401, d12, None),
        (-22.986, 3.3, 1.77279),
        (-13.394, 2.5, None),
        (-11.549, 1.2, 1.84042),  # 15
        (-27.441, 2.6, None),
        (-15.95, 1.3, 1.62041),
        (-68.571, d18, None),  # 18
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
