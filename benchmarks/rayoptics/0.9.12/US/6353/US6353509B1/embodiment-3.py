"""Wide-angle lens, 6 elements, f = 1, f/2.2, half field 31.6 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-2.5851025, -5.497821e-05, -1.824476e-09, -3.441003e-13, -1.582309e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1056, 0.09881, 1.7725),  # 1
    (0.6575, 0.7311, None),
    (1.4342, 0.28021, 1.83481),
    (-1.9158, 0.14116, None),
    (0.0, 0.42347, None),  # 5
    (-0.7823, 0.08469, 1.84666),
    (2.3156, 0.03064, None),
    (0.0, 0.25579, 1.7725),
    (-1.135, 0.02823, None),
    (28.7723, 0.31221, 1.713),  # 10
    (-1.3856, 0.19374, None),
    (1.9088, 0.27518, 1.49018),
    (-220.2414, 0.1, None),
    (0.0, 0.42347, 1.51633),
    (0.0, 0.5268, None),  # 15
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
