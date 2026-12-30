"""Wide-angle lens with a diffractive surface, 2 elements, 5.1998 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0062286, -0.00033614, 2.2964e-05, -5.8357e-07),
    2: (0.0, 0.0083847, -5.9485e-05, 8.4662e-06, 4.3637e-06),
    4: (0.0, -0.0014591, 6.0927e-05, -6.4239e-05, 8.9952e-06),
    6: (0.0, 4.3366e-07, -4.5855e-08, 1.9687e-09, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.0529, 0.8177, 1.52542),  # 1
    (4.1302, 7.7846, None),
    (0.0, 2.1456, None),
    (11.5464, 2.0451, 1.52542),
    (-5.2476, 0.0, 1001.0),  # 5
    (-5.247278, 3.0, None),
    (0.0, 1.6, 1.51633),
    (0.0, 2.02, 1.51633),
    (0.0, 1.6, None),
    (0.0, 0.75, 1.48749),  # 10
    (0.0, 1.2128, None),  # 11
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
