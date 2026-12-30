"""Miniature camera lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.3005, -0.04475, -0.3002, 1.436, -3.595, -6.826, 39.01, -27.66, -35.58, -11.25),
    4: (30.7, -0.1044, -0.4187, 0.5266, 1.994, -20.4, -25.53, 179.8, -30.19, -327.1),
    5: (-1802.0, -0.6085, 1.068, -6.408, 1.854, 31.56, -68.53, -29.28, -78.29, -239.5),
    8: (-1000.0, 0.05002, -0.04435, 0.01406, -0.01776, 0.0002029, 0.01411, 0.0001418, -0.008195, 0.002898),
    9: (0.3736, 0.1028, 0.036, -0.0161, -0.0008223, 0.001527, 8.519e-05, 0.0, 0.0, 0.0),
    12: (-100000000000.0, 0.1606, -0.2456, 0.1465, -0.02586, -0.005853, 0.000895, 0.000444, 5.743e-05, -3.681e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.032, 0.33, 1.507),  # 1
    (0.0, 0.492, 1.591),
    (0.0, 0.085, 1.574),
    (7.358, 0.285, None),
    (-9.077, 0.25, 1.574),  # 5
    (0.0, 0.65, 1.591),
    (0.0, 0.25, 1.574),
    (-119.059, 0.448, None),
    (-1.884, 0.05, 1.574),
    (0.0, 0.3, 1.591),  # 10
    (0.0, 0.1, 1.574),
    (4.406, 0.049, None),  # 12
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
out["bf"] = focus(lens)
print(json.dumps(out))
