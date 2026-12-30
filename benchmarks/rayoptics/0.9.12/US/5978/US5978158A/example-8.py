"""Wide-angle lens with a diffractive surface, 3 elements, 5.1587 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00035131, -7.5155e-06, 5.3923e-07, -1.7821e-08),
    7: (0.0, 0.0015188, -4.5506e-06, 3.738e-07, 2.0762e-09),
    8: (0.0, 3.2781e-07, -2.621e-08, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.6201, 2.2412, 1.49241),  # 1
    (261.4476, 0.15, None),
    (19.059, 0.7, 1.49241),
    (2.6155, 3.7498, None),
    (0.0, 2.9187, None),  # 5
    (18.914, 3.3951, 1.6779),
    (-5.2254, 1.4776, None),
    (78000.0, 0.0, 1001.0),
    (0.0, 1.5, 1.49241),
    (0.0, 1.15, None),  # 10
    (0.0, 1.6, 1.51633),
    (0.0, 2.02, 1.51633),
    (0.0, 1.6, None),
    (0.0, 0.75, 1.48749),
    (0.0, 0.9899, None),  # 15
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
