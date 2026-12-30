"""Lens group that lights the mask of a wafer scanner, 193 nm, 488 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.613, -9.1133e-09, 1.0931e-12, -1.1885e-16, 4.3105e-21),
    4: (-3.5118, 2.6731e-08, -1.1221e-12, 7.9601e-17, -4.1294e-21),
    11: (0.0, -5.5586e-08, 4.358e-12, -1.9413e-16, 2.391e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 15.59, None),  # 1
    (260.32, 39.87, 1.5603),
    (567.25, 135.51, None),
    (234.09, 15.0, 1.5603),
    (180.39, 259.04, None),  # 5
    (0.0, 206.08, None),
    (1539.49, 38.23, 1.5603),
    (-306.69, 52.29, None),
    (130.37, 52.39, 1.5603),
    (844.68, 15.14, None),  # 10
    (0.0, 5.86, 1.5603),
    (100.69, 79.74, None),  # 12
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
out["image"] = focus(lens)
out["image_height"] = None  # this program cannot calculate it
print(json.dumps(out))
