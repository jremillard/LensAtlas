"""Small fast projection lens f/1.1, 4.6 mm, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.8097, -0.003447, 0.004555, -0.002147, 0.0004571, -4.593e-05, 0.0),
    2: (-5.01, -0.006084, 0.001964, -0.001068, 0.0001591, -1.183e-05, 0.0),
    3: (-0.8369, 0.09149, -0.0267, 0.02476, -0.008081, 0.0009414, 0.0),
    4: (-2.452, -0.05077, 0.02268, 0.002078, -0.0008299, -0.0001324, 4.267e-05),
    5: (-0.9256, -0.02152, 0.008693, -0.002465, 0.0003974, -3.249e-05, 1.01e-06),
    6: (0.4819, -0.03239, 0.01178, -0.003011, 0.0004276, -3.137e-05, 8.91e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.975, 1.302, 1.545),  # 1
    (29.868, 1.858, None),
    (-1.039, 0.433, 1.636),
    (-1.2, 0.065, None),
    (3.229, 1.33, 1.636),  # 5
    (5.358, 1.11, None),
    (0.0, 0.7, 1.516),
    (0.0, 0.2, None),  # 8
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
