"""Viewfinder with a tele converter of two lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-2.049, -7.25e-05, -9.19e-07, 7.03e-10),
    8: (-0.18, -7.21e-05, 4.01e-06, 1.91e-06),
    9: (-0.518, -6.29e-05, 9.17e-05, 8.11e-07),
    14: (2.328, 0.000613, 7.96e-06, 0.0),
    17: (-29.343, 0.000245, -3.88e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.063, 2.69, 1.49154),  # 1
    (-27.373, 1.5, None),
    (6.996, 2.237, 1.49154),
    (-27.696, 0.526, None),
    (-27.516, 1.347, 1.585),  # 5
    (5.006, 2.676, None),
    (14.004, 1.04, 1.49154),
    (4.418, 2.82, None),
    (-4.938, 1.03, 1.49154),
    (-9.726, 0.263, None),  # 10
    (10.101, 2.13, 1.49154),
    (-29.529, 3.836, None),
    (17.798, 2.52, 1.49154),
    (-13.587, 1.084, None),
    (0.0, 13.79, 1.49154),  # 15
    (0.0, 4.787, None),
    (14.981, 27.5, 1.49154),
    (0.0, 0.3, None),
    (36.904, 2.2, 1.49154),
    (-19.251, 15.0, None),  # 20
    (0.0, 0.0, None),  # 21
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
out["dioptre"] = 1000 / focus(lens)
print(json.dumps(out))
