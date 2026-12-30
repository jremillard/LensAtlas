"""Projection zoom lens, 24 elements, -12.483 mm, f/2.8 to 3.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 36
EPD = 0.62  # no value depends on it

POSITIONS = {  # d21, d27, d46
    1: (18.207, 39.408, 0.5),
    2: (36.301, 6.143, 15.671),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.2503e-05, -6.5962e-08, 1.3254e-10, -1.1921e-13),
    3: (0.0, -3.3691e-05, 3.5281e-08, -1.4742e-10, 1.8871e-13),
}  # fmt: skip


def rows(d21, d27, d46):
    """Surfaces 1 to 48: radius (0 is flat), thickness, index."""
    return [
        (72.186, 2.8, 1.516),  # 1
        (19.948, 4.437, None),
        (19.86, 2.0, 1.772),
        (16.975, 10.541, None),
        (-44.477, 0.7, 1.497),  # 5
        (20.994, 2.977, None),
        (42.96, 7.234, 1.835),
        (-41.162, 4.714, None),
        (18.506, 4.205, 1.755),
        (-78.206, 0.5, None),  # 10
        (-295.881, 0.7, 1.762),
        (11.892, 9.106, None),
        (56.973, 5.363, 1.755),
        (-12.0, 0.7, 1.762),
        (-24.812, 2.065, None),  # 15
        (596.995, 0.7, 1.755),
        (26.4, 1.963, None),
        (142.398, 3.354, 1.755),
        (-35.358, 20.433, None),
        (60.596, 5.555, 1.808),  # 20
        (-108.081, d21, None),
        (93.205, 1.952, 1.762),
        (120.974, 6.915, None),
        (-43.377, 1.2, 1.678),
        (-350.336, 3.521, None),  # 25
        (-296.503, 5.698, 1.762),
        (-48.924, d27, None),
        (384.04, 5.642, 1.678),
        (-58.862, 1.064, None),
        (34.645, 3.799, 1.762),  # 30
        (59.975, 0.5, None),
        (17.493, 7.88, 1.595),
        (119.316, 0.652, None),
        (130.173, 0.966, 1.626),
        (12.348, 12.925, None),  # 35
        (0.0, 3.039, None),
        (-12.831, 0.7, 1.762),
        (45.488, 0.5, None),
        (28.783, 3.479, 1.595),
        (-13.635, 8.282, None),  # 40
        (-10.036, 0.7, 1.626),
        (1510.153, 2.001, None),
        (-38.332, 3.55, 1.835),
        (-21.008, 0.5, None),
        (-183.79, 6.374, 1.835),  # 45
        (-23.745, d46, None),
        (75.054, 3.897, 1.835),
        (-434.7, 40.0, None),  # 48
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
