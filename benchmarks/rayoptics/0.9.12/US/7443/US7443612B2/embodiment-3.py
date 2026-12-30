"""Camera lens, 6 elements, 24.09 mm, f/2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    5: (-1.0867823, 8.4925121e-05, -0.00063368879, 3.9748866e-05, 1.1784829e-05, -3.3611806e-06, 5.1150505e-07, 5.7792872e-09, -4.7493293e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.1761525, 0.00020417571, -0.00033849087, 9.1067197e-05, -1.8592588e-05, 6.2185027e-06, -4.9447108e-07, -1.5816336e-08, 3.7262411e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-1.7463097, 0.0018443179, -0.0013927889, 0.00028421979, -3.2450596e-05, -9.9636202e-07, 6.3377599e-07, -5.6679265e-08, 2.343747e-09, -1.153936e-10, 8.2513151e-13, -2.1214361e-14, 1.9609618e-14, 2.8407276e-15, 2.2586692e-16, 1.147923e-17, -1.3398578e-19, -1.4822994e-19, -1.777509e-20),
    10: (0.1897716, 0.0021544101, -0.0011283663, 0.00012651211, -1.0681025e-05, 1.3411412e-06, -3.0533537e-07, 3.4302728e-08, -1.4935165e-09, 1.8671721e-11, -1.2599477e-12, 6.0150785e-15, 1.7544546e-16, -3.2399074e-16, -1.0113955e-17, -1.0023839e-18, -3.1733698e-20, -1.4082113e-21, 6.4196247e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-24.72, 1.9, 1.80518),  # 1
    (-143.03, 0.2, None),
    (10.52, 4.61, 1.72916),
    (-596.1, 2.53, None),
    (-44.69, 1.2, 1.68458),  # 5
    (195.43, 1.91, None),
    (-39.26, 3.63, 1.744),
    (-12.42, 1.85, None),
    (-624.66, 3.0, 1.49023),
    (1284.95, 1.74, None),  # 10
    (-12.85, 1.0, 1.54814),
    (131.66, 7.852273, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
