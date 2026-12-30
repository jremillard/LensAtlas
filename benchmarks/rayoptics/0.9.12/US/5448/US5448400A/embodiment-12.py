"""Zoom viewfinder with prisms for total reflection. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8, d10
    1: (0.263, 8.287, 3.58, 0.67),
    2: (4.108, 4.442, 3.0, 1.25),
    3: (8.287, 0.263, 3.58, 0.67),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-2.049, -7.25e-05, -9.19e-07, 7.03e-10),
    4: (-0.18, -7.21e-05, 4.01e-06, 1.91e-06),
    5: (-0.518, -6.29e-05, 9.17e-05, 8.11e-07),
    10: (2.328, 0.000613, 7.96e-06, 0.0),
    13: (-38.343, 0.000245, -3.88e-06, 0.0),
}  # fmt: skip


def rows(d2, d6, d8, d10):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (20.063, 2.69, 1.49154),  # 1
        (-27.373, d2, None),
        (14.004, 1.04, 1.49154),
        (4.418, 2.82, None),
        (-4.938, 1.03, 1.49154),  # 5
        (-9.726, d6, None),
        (10.101, 2.13, 1.49154),
        (-29.529, d8, None),
        (17.798, 2.52, 1.49154),
        (-13.587, d10, None),  # 10
        (0.0, 15.13, 1.5258),
        (0.0, 5.13, None),
        (17.069, 27.5, 1.5258),
        (0.0, 0.3, None),
        (36.904, 2.2, 1.49154),  # 15
        (-19.251, 15.0, None),
        (0.0, 0.0, None),  # 17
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
table = rows(*POSITIONS[1])
lens = build(table)
out["dioptre"] = 1000 / focus(lens)
print(json.dumps(out))
