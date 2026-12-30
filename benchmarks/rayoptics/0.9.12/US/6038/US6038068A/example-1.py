"""US6038068A, example 1: lens for the prime focus of an 8.2 m telescope. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.00835, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 1.0857e-09, 2.7514e-15, -8.5727e-20, 4.5254e-24),
    9: (0.0, 2.0723e-09, 2.0978e-16, 5.1666e-19, -3.6646e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-30000.0, -14127.0, "mirror"),  # 1
    (-388.46602, -56.0, 1.51633),
    (-390.02138, -428.4, None),
    (-1158.43358, -16.0, 1.51633),
    (-251.2713, -144.3, None),  # 5
    (956.0, -14.0, 1.567322),
    (0.0, -30.0, 1.569069),
    (1000.0, -10.0, None),
    (-331.43254, -41.0, 1.51633),
    (1890.05289, -165.0, None),  # 10
    (0.0, -15.0, 1.51633),
    (0.0, -1.00006, None),  # 12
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
