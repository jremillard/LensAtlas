"""Wide-angle lens, 5 elements, 0.93 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.047  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -0.003904487, -0.01681899, 0.007896167, -0.001638335, 0.0001647444, -6.491633e-06),
    4: (-10.8, 0.2398638, -0.09918802, 0.01209868, 0.0, 0.0, 0.0),
    5: (0.0, 0.1152417, 0.00381448, -0.01533138, 0.002884126, -2e-16, 0.0),
    6: (0.0, 0.1023612, -0.02278481, 0.02887793, 0.0, 0.0, 0.0),
    10: (0.0, -0.04978045, -0.1158165, 0.1138644, -0.08197834, 0.0, 0.0),
    11: (0.0, -0.002296058, -0.03377176, 0.01310583, -0.00725748, 0.001537473, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.0636, 1.0, 1.744),  # 1
    (2.8886, 2.994, None),
    (28.0, 0.5, 1.535),
    (1.8, 0.2879, None),
    (7.6453, 2.0459, 1.661),  # 5
    (33.4017, 1.0738, None),
    (0.0, 0.3474, None),
    (2.0938, 1.6995, 1.553),
    (-1.7925, 0.05, None),
    (-232.6656, 0.7814, 1.661),  # 10
    (31.0419, 0.3308, None),
    (0.0, 0.61, 1.517),
    (0.0, 1.2473, None),  # 13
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
out["bf"] = focus(lens)
print(json.dumps(out))
