"""Zoom lens, 10 elements, 29 to 57.997 mm, f/2.9 to 5.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d18
    1: (3.8905, 8.8773, 5.997),
    2: (9.246, 1.0, 33.736),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-97.78951817, 0.0001133423111, 2.454643376e-07, 6.44797026e-09, -4.312734797e-11),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-18.393, 1.56, 1.84666),  # 1
        (-29.446, 0.1, None),
        (-145.958, 2.2, 1.56907),
        (-20.154, d4, None),
        (-17.432, 0.8, 1.62041),  # 5
        (8.268, 3.25, 1.81474),
        (200.0, 0.19, None),
        (1999.8, 3.85, 1.497),
        (-20.176, 0.12, None),
        (-135.644, 6.0, 1.5924),  # 10
        (-8.175, 1.2, 1.84666),
        (-13.54, d12, None),
        (-54.766, 1.99, 1.84666),
        (-26.246, 0.12, None),
        (-75.802, 1.2, 1.62299),  # 15
        (35.567, 6.48, None),
        (-14.223, 1.2, 1.7725),
        (-40.331, d18, None),  # 18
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
print(json.dumps(out))
