"""Miniature camera lens, 4 elements, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.451, 0.0264, 0.00857, -0.00145, 0.00101),
    2: (1.0, 0.119, -0.0969, 0.0561, -0.0152),
    3: (1.0, -0.223, 0.161, -6.37, 17.3),
    4: (0.451, -0.387, -0.164, -0.784, -0.671),
    5: (-1.0, -0.202, -0.189, 0.192, -0.671),
    6: (-0.85, 0.154, -0.209, -0.0235, 0.11),
    7: (-1.0, 0.823, -1.49, 1.14, -0.257),
    8: (-1.0, 0.0469, -0.114, 0.0458, -0.007),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.809, 0.813, 1.531),  # 1
    (1592.2, 0.487, None),
    (64.816, 0.558, 1.531),
    (-2.347, 0.24, None),
    (-11.603, 0.734, 1.834),  # 5
    (-0.935, 0.268, None),
    (-0.538, 0.4, 1.585),
    (-1100.0, 0.2, None),
    (0.0, 0.1, 1.517),
    (0.0, 0.2, None),  # 10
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
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
