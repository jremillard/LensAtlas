"""Miniature camera lens, 6 elements, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.02841, 0.00060343, -0.0003437, 0.00023442, -4.9105e-05, 0.0, 0.0),
    2: (-99.0, -0.0054121, 0.0052825, -0.0019155, 0.00028056, -1.9261e-05, 0.0),
    3: (5.3254, -0.019756, 0.013463, -0.0049561, 0.0010525, -0.00011575, 0.0),
    4: (0.0, -0.013771, 0.010445, -0.0025179, 0.00043655, 0.0, 0.0),
    5: (99.0, -0.029215, -0.00021788, -0.00076378, -0.00019526, 0.0, 0.0),
    6: (4.4803, -0.031784, 0.0044117, -0.00085439, 2.7208e-05, 0.0, 0.0),
    7: (-0.29803, 0.0015279, 0.00011307, 7.7762e-05, 1.7347e-05, 4.4815e-08, 0.0),
    8: (0.0, 0.0012468, 0.00048264, 1.7443e-05, 6.363e-06, -1.7403e-08, 0.0),
    9: (0.0, 0.0041248, 0.00013983, 6.6016e-05, 3.2594e-06, -8.8485e-07, 0.0),
    10: (-6.0651, -0.0054178, 0.0028885, -0.00067704, 7.8788e-05, -3.4434e-06, 0.0),
    11: (-12.84, -0.018999, 0.0013665, 2.7447e-05, -3.8745e-06, -3.0647e-08, 5.2018e-09),
    12: (-2.9249, -0.017323, 0.0020563, -0.00017497, 8.1473e-06, -1.7565e-07, 1.3955e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.982, 1.3, 1.605),  # 1
    (62.275, 0.175, None),
    (8.833, 0.5, 1.643),
    (3.427, 0.823, None),
    (-496.112, 0.8, 1.544),  # 5
    (-4.826, 0.05, None),
    (-3.105, 0.6, 1.636),
    (-3.538, 0.05, None),
    (-3.648, 0.9, 1.544),
    (-4.25, 0.353, None),  # 10
    (5.005, 1.654, 1.544),
    (2.699, 0.537, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.77, None),  # 14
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
