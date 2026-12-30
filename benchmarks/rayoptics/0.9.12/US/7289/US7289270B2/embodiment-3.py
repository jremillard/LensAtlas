"""Wide-angle projection lens with room for a mirror, 88.6 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15
    1: (-1.7319, 0.044217, 0.016343, -0.0024219, -0.0020964, 6.1676e-05, 0.00019917, 4.2156e-06, -1.1048e-05, -9.5314e-07, 5.4029e-07, -1.2984e-08, -4.1142e-10, -6.2779e-10),
    2: (-0.6596, 0.041574, 0.017776, -0.0012588, -0.001661, -0.00012156, 5.1895e-05, 5.4903e-06, 5.5479e-06, 2.0401e-06, -1.1125e-06, -3.299e-09, -3.8271e-09, 5.5742e-09),
    10: (0.0, 0.0, 0.058879, 0.0, 0.010139, 0.0, -0.0060323, 0.0, -0.00065869, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 0.072023, 0.0, 0.013717, 0.0, -0.0023093, 0.0, -0.0021867, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.3381, 0.6176, 1.491),  # 1
    (-6.4393, 1.3709, None),
    (-23.8106, 0.2583, 1.63854),
    (2.6183, 10.6833, None),
    (7.9882, 0.2976, 1.80518),  # 5
    (-32.0648, 0.575, None),
    (0.0, 1.3475, None),
    (0.0, 0.4047, None),
    (0.0, 1.0668, None),
    (-11.5612, 0.2583, 1.491),  # 10
    (-11.6823, 0.2206, None),
    (17.6272, 0.5701, 1.51633),
    (-2.0796, 0.1123, 1.834),
    (2.7989, 0.8574, 1.48749),
    (-2.9115, 0.5508, None),  # 15
    (19.0041, 0.8615, 1.48749),
    (-2.4887, 1.735, None),
    (0.0, 2.0213, 1.80518),
    (0.0, 2.4705, 1.61272),
    (0.0, 0.0, None),  # 20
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
out["image"] = focus(lens)
print(json.dumps(out))
