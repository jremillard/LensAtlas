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
    1: (0.2688, -0.03546, -0.443, 1.98, -3.605, -9.849, 41.06, -31.83, -7.537, -54.19),
    4: (5.34, 0.006522, -0.1058, 1.046, -2.184, -17.23, 57.47, 13.66, -30.19, -327.1),
    5: (-14.22, -0.4543, 0.4281, -5.903, 6.893, 17.8, -50.61, -30.4, -82.85, -239.5),
    8: (-1000.0, 0.07941, -0.0973, 0.03848, 0.002471, -0.008244, -0.001068, 0.001246, 0.0002664, -0.000122),
    9: (-3.343, 0.1334, -0.02671, -0.004747, 0.001237, 0.000867, -0.0001959, 0.0, 0.0, 0.0),
    12: (-1000.0, 0.1775, -0.3192, 0.1618, -0.01871, -0.006078, 0.0006973, 0.0002866, 2.898e-05, -1.947e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.929, 0.32, 1.507),  # 1
    (0.0, 0.367, 1.565),
    (0.0, 0.129, 1.574),
    (5.0, 0.4, None),
    (-5.074, 0.094, 1.574),  # 5
    (0.0, 0.952, 1.487),
    (0.0, 0.177, 1.574),
    (-162.583, 0.17, None),
    (-1.727, 0.05, 1.574),
    (0.0, 0.3, 1.82),  # 10
    (0.0, 0.17, 1.574),
    (5.722, 0.049, None),  # 12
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
