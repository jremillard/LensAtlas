"""Miniature camera lens, 4 elements, 4.2 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (9.3136, -0.034448, 0.050893, -0.15307, 0.16175, 0.0),
    5: (-0.43108, 0.12203, -0.014423, 0.013706, 0.0093593, 0.0),
    6: (-2.0012, 0.11227, 0.0022808, -0.0086485, 0.0075561, -0.0020784),
    7: (-0.63135, 0.086765, 0.020515, -0.0088726, -0.0017046, 0.0010461),
    8: (-10.555, -0.024045, -0.0018158, 0.0016815, -0.00032175, -0.00017803),
    9: (-4.8737, -0.042339, 0.009328, -0.0022008, 0.00021697, -1.49e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.917, 1.1, 1.51633),  # 1
    (-8.052, 0.2, None),
    (0.0, 0.2, None),
    (-3.422, 1.2, 1.5304),
    (-1.083, 0.31, None),  # 5
    (-0.732, 0.86, 1.583),
    (-1.527, 0.1, None),
    (2.426, 1.07, 1.5304),
    (2.322, 1.787924, None),  # 9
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
