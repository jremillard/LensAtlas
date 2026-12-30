"""Wide-angle lens with a diffractive surface, 3 elements, 5.0304 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -8.205e-07, 3.599e-08, 2.7916e-08, -3.5372e-09),
    10: (0.0, 0.0010962, 2.1851e-05, 1.7086e-06, -4.4857e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.1841, 2.6305, 1.84666),  # 1
    (47.3824, 0.8494, None),
    (12.2804, 0.7131, 1.48749),
    (2.9021, 3.4903, None),
    (0.0, 1.4054, None),  # 5
    (0.0, 1.5, 1.45851),
    (40720.0, 0.0, 1001.0),
    (0.0, 0.9958, None),
    (16.1274, 3.0, 1.762),
    (-5.4552, 0.25, None),  # 10
    (0.0, 1.6, 1.51633),
    (0.0, 2.02, 1.51633),
    (0.0, 1.6, None),
    (0.0, 0.75, 1.48749),
    (0.0, 1.57, None),  # 15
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
