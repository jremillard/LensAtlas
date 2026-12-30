"""Projection lens, 13 elements, focal length 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.2, 0.00082863, 0.0023512, -0.00020399, -5.4961e-05, 1.2158e-05, -6.1068e-07, -4.0457e-08, 4.4062e-09, -2.7728e-11, -4.7533e-12),
    2: (-3.7978, 0.0013856, 0.001823, -0.00029573, 1.594e-05, 3.2056e-08, -4.5558e-07, 6.3425e-08, 2.1559e-09, -7.6175e-10, 3.261e-11),
    17: (0.0, 0.0, 0.011539, -0.0039525, 0.0025277, 0.00054562, -0.00060454, 0.00023535, -3.5351e-05, 0.0, 0.0),
    18: (0.0, 0.0, 0.010175, -0.00033576, 0.0016595, -0.0014731, 0.00067849, 0.00010855, -8.9259e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-17.3977, 1.705, 1.491),  # 1
    (40.5771, 0.6089, None),
    (16.0808, 0.682, 1.713),
    (7.5466, 2.3112, None),
    (16.4546, 0.5359, 1.713),  # 5
    (5.8436, 3.0933, None),
    (-21.5908, 0.4384, 1.7725),
    (6.0353, 2.8673, 1.58144),
    (-123.8353, 15.2909, None),
    (0.0, 1.4614, None),  # 10
    (0.0, 0.9576, None),
    (3.6391, 0.7324, 1.84666),
    (11.6845, 0.565, None),
    (-34.742, 0.2436, 1.804),
    (2.2889, 1.8682, 1.497),  # 15
    (-5.3871, 0.1703, None),
    (-4.7244, 0.7306, 1.51007),
    (-5.976, 0.0928, None),
    (1740.9289, 1.373, 1.48749),
    (-3.0446, 0.2436, 1.8061),  # 20
    (4.7709, 1.748, 1.497),
    (-5.3534, 0.0731, None),
    (16.119, 1.945, 1.497),
    (-4.4593, 6.5897, None),
    (0.0, 0.2558, 1.5168),  # 25
    (0.0, 0.0006496065, None),  # 26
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
