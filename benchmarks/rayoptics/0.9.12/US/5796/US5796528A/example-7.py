"""Wide-angle lens for an image sensor, 5.15 mm, f/2.8, example 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.000811, 6.3995e-08, -1.6766e-05, 1.1751e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.0488, 0.75, 1.51742),  # 1
    (3.9076, 3.8, None),
    (-61.657, 1.9, 1.84666),
    (-8.1908, 2.3854, None),
    (0.0, 1.2569, None),  # 5
    (-5.3626, 0.8, 1.84666),
    (14.0, 3.0, 1.72916),
    (-5.523, 0.2, None),
    (17.1996, 3.2, 1.56384),
    (-8.2837, 1.5, None),  # 10
    (0.0, 1.6, 1.51633),
    (0.0, 2.3, 1.54771),
    (0.0, 1.5, None),
    (0.0, 0.75, 1.48749),
    (0.0, 1.214, None),  # 15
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
