"""Zoom lens, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d21
    1: (8.7178, 8.6421, 6.521),
    2: (1.5, 1.1785, 35.865),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-41.7255750051, 0.0002149272994696, -2.477580347496e-06, 3.917726083874e-08, -2.825440769875e-10),
    15: (0.0, -8.013642300737e-06, -9.849692443143e-08, -4.016660534087e-10, -1.653245428305e-12),
}  # fmt: skip


def rows(d4, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-472.291, 1.76, 1.702),  # 1
        (24.341, 3.6, None),
        (33.837, 2.52, 1.84666),
        (1469.995, d4, None),
        (0.0, 2.67, None),  # 5
        (22.527, 4.5, 1.58913),
        (-13.461, 3.53, 1.81474),
        (32.067, 0.85, None),
        (-47.523, 1.11, 1.80518),
        (-140.9, 0.29, None),  # 10
        (-53.073, 1.77, 1.713),
        (-19.074, 0.1, None),
        (106.317, 3.0, 1.84666),
        (38.45, 5.0, 1.744),
        (-18.784, d15, None),  # 15
        (-64.742, 2.91, 1.84666),
        (-25.928, 0.12, None),
        (-65.354, 1.76, 1.7995),
        (58.26, 7.27, None),
        (-13.725, 1.76, 1.8042),  # 20
        (-40.624, d21, None),  # 21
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
print(json.dumps(out))
