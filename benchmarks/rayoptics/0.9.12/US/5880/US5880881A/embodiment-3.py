"""Viewfinder, angular magnification 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.6, 0.00014727, -2.3233e-05, 1.9346e-07),
    2: (0.0, 0.0011318, -7.2608e-06, 0.0),
    8: (-0.6, 5.6612e-05, -1.0739e-06, 1.8723e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.191, 4.0, 1.49241),  # 1
    (-6.238, 0.6, None),
    (0.0, 9.4, 1.52542),
    (0.0, 1.0, None),
    (28.0, 26.7, 1.52542),  # 5
    (-57.647, 1.5, None),
    (20.611, 2.8, 1.49241),
    (-24.484, 16.0, None),
    (0.0, 0.0, None),  # 9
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


def angular_magnification(opm):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    ray = opm["analysis_results"]["parax_data"].pr_ray
    return abs(float(ray[-2][1]) / float(ray[0][1]))


out = {}
lens = build(ROWS)
out["gamma"] = angular_magnification(lens)
print(json.dumps(out))
