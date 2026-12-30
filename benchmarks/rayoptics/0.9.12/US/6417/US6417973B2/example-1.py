"""Zoom lens, 7 elements, 4.505 to 12.89 mm, f/2.501 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d11, d13, d18
    1: (13.21884, 2.16583, 0.76457, 1.202438),
    2: (4.97007, 7.95914, 0.59671, 1.195931),
    3: (2.0, 13.39659, 0.59784, 1.191839),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.00097049, 1.6918e-08, -1.9046e-06),
    7: (0.0, -0.00032379, -3.5165e-07, -1.0605e-06),
    11: (0.0, 0.0020613, 8.677e-05, 7.3857e-06),
}  # fmt: skip


def rows(d5, d11, d13, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-299.4763, 0.8, 1.8061),  # 1
        (10.7304, 0.8, 1.6935),
        (5.0005, 2.3163, None),
        (9.8142, 1.0491, 1.84666),
        (24.5391, d5, None),  # 5
        (0.0, 1.0, None),
        (5.1442, 4.9417, 1.8061),
        (-24.5946, 0.5, 1.84666),
        (3.5926, 0.2907, None),
        (4.2678, 1.1213, 1.6935),  # 10
        (17.426, d11, None),
        (32.3232, 1.3472, 1.8061),
        (-16.8384, d13, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.5, 1.54771),  # 15
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, d18, None),  # 18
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
