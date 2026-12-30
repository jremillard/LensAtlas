"""Projection lens, 20 elements, -6.9 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 6.371e-05, -2.364e-07, 5.192e-10, -3.71e-13, -3.717e-16, 9.1204e-19),
    2: (0.0, 1.631e-05, 2.296e-07, -5.662e-09, 5.797e-12, 1.637e-13, -6.2823e-16),
    36: (0.0, -2.317e-05, -4.911e-09, 6.517e-11, -1.291e-13, -2.623e-16, 7.3652e-19),
    37: (0.0, 1.296e-06, -1.537e-08, 8.563e-11, -1.961e-13, 2.242e-16, -1.5633e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (63.814, 3.92, 1.82),  # 1
    (13.659, 4.35, None),
    (16.654, 3.61, 1.772),
    (8.111, 5.77, None),
    (1050.049, 1.0, 1.805),  # 5
    (13.303, 1.48, None),
    (31.609, 1.87, 1.772),
    (-295.242, 0.5, None),
    (31.218, 13.76, 1.772),
    (-15.179, 0.62, None),  # 10
    (139.551, 1.49, 1.696),
    (-15.54, 1.24, 1.805),
    (10.662, 3.23, 1.563),
    (-26.383, 17.09, None),
    (38.949, 4.5, 1.805),  # 15
    (-107.135, 0.29, None),
    (18.445, 6.02, 1.805),
    (40.195, 19.01, None),
    (-11.729, 1.5, 1.834),
    (-166.339, 2.55, None),  # 20
    (-26.706, 3.98, 1.805),
    (-20.649, 0.5, None),
    (-77.267, 5.0, 1.834),
    (-20.071, 0.5, None),
    (64.062, 2.16, 1.834),  # 25
    (2887.146, 0.5, None),
    (25.054, 2.97, 1.805),
    (46.969, 20.16, None),
    (-13.25, 2.0, 1.487),
    (-10.532, 1.87, None),  # 30
    (-10.068, 2.26, 1.805),
    (25.857, 6.75, 1.651),
    (-27.304, 1.27, None),
    (-213.988, 5.78, 1.487),
    (-29.328, 0.5, None),  # 35
    (-625.0, 10.0, 1.755),
    (-22.19, 2.0, None),
    (0.0, 30.0, 1.516),
    (0.0, 19.0, 1.805),
    (0.0, 3.081369, None),  # 40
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
