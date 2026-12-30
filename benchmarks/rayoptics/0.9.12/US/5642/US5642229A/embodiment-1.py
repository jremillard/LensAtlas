"""Projection lens for a television tube, 140.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2845.38  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.349258, -7.32615e-08, 1.60089e-11, -1.24397e-15, -4.47168e-20),
    2: (-1.355255, 2.79429e-08, 2.6756e-11, -1.69829e-15, 9.86783e-20),
    9: (24.254848, -8.44382e-07, 4.04277e-11, -3.6233e-15, 3.07655e-18),
    10: (10.616728, -9.45487e-07, 1.39651e-10, -1.49841e-14, 2.98915e-18),
    11: (-10.469533, -1.45079e-06, -3.15598e-10, 6.61905e-14, -2.38885e-17),
    12: (2.861217, -1.20053e-06, -3.92958e-10, 8.61659e-14, -1.68525e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (145.988, 7.31, 1.492),  # 1
    (201.352, 23.828, None),
    (-417.76, 10.0, 1.5168),
    (-1018.771, 30.322, None),
    (101.112, 27.0, 1.5891),  # 5
    (-31010.981, 0.5, None),
    (627.908, 19.635, 1.5168),
    (-574.696, 16.554, None),
    (-330.073, 10.5, 1.492),
    (-232.077, 30.929, None),  # 10
    (207.706, 10.418, 1.492),
    (468.797, 20.124, None),
    (-65.227, 4.0, 1.5168),
    (-95.0, 7.0, None),
    (-95.0, 3.5, 1.62),  # 15
    (0.0, 15.0, 1.3997),
    (0.0, 7.0, 1.5374),  # 17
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["p1_over_p0"] = None  # this program cannot calculate it
print(json.dumps(out))
