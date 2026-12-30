"""Miniature camera lens, 6 elements, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.177, 0.00108, -0.000554, 0.000399, -6.19e-05, 0.0, 0.0),
    2: (99.0, -0.00551, 0.00494, -0.00096, -0.000182, 4.34e-05, 0.0),
    3: (-13.3, -0.0246, 0.0131, -0.0044, 0.000306, 4.22e-05, 0.0),
    4: (0.0, -0.0372, 0.0153, -0.00496, 0.000625, 0.0, 0.0),
    5: (-94.7, -0.0108, 0.000585, 0.000772, -0.000286, 0.0, 0.0),
    6: (1.7, -0.00811, 0.00241, -0.000571, 4.64e-05, 0.0, 0.0),
    10: (-4.32, -0.0132, 0.00272, -0.000445, 5.99e-05, -2.79e-06, 0.0),
    11: (-45.5, -0.0162, 0.0012, 3.57e-05, -3.7e-06, -3.96e-08, 4.75e-09),
    12: (-6.23, -0.00996, 0.00105, -9.84e-05, 6.1e-06, -2.37e-07, 4.37e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.039, 1.3, 1.544),  # 1
    (94.747, 0.205, None),
    (5.238, 0.5, 1.643),
    (2.738, 0.552, None),
    (27.918, 0.8, 1.544),  # 5
    (-7.084, 0.05, None),
    (-5.99, 0.6, 1.636),
    (-8.778, 0.267, None),
    (-6.229, 1.8, 1.544),
    (-1.872, 0.146, None),  # 10
    (-102.399, 1.156, 1.544),
    (1.864, 1.0, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.361, None),  # 14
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
