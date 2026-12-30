"""Miniature camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2607, -0.03857, -0.4444, 2.025, -3.398, -10.39, 33.7, -25.01, 9.604, 2.944),
    4: (6.72, 0.008359, -0.2423, 3.094, -12.9, 3.209, 54.92, 13.66, -30.19, -327.1),
    5: (-40.78, -0.5199, 0.4186, -6.256, 9.14, 14.09, -59.82, -29.28, -78.29, -239.5),
    6: (-100000.0, 0.08582, -0.11, 0.05117, 0.0007913, -0.008594, -0.001245, 0.001174, 0.0002408, -9.665e-05),
    7: (-2.901, 0.1455, -0.0246, -0.004527, 0.0007748, 0.0006755, -0.0001322, 0.0, 0.0, 0.0),
    10: (-1000.0, 0.1779, -0.3197, 0.1559, -0.0171, -0.005072, 0.0004573, 0.0002457, 2.663e-05, -1.611e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.919, 0.35, 1.507),  # 1
    (0.0, 0.394, 1.59),
    (0.0, 0.08, 1.574),
    (5.0, 0.403, None),
    (-4.409, 1.249, 1.574),  # 5
    (-175.543, 0.163, None),
    (-1.837, 0.05, 1.574),
    (0.0, 0.301, 1.59),
    (0.0, 0.13, 1.574),
    (6.557, 0.058, None),  # 10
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
