"""Camera lens, 11 elements, 12.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.61  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.819, -4.5482e-05, -3.042e-07, -1.0248e-09),
    18: (0.0, 2.8776e-05, 1.2964e-08, -1.8297e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (27.1466, 2.0, 1.72916),  # 1
    (14.9781, 6.7472, None),
    (19.4345, 2.0, 1.72916),
    (13.9731, 2.7937, None),
    (16.9952, 2.0, 1.497),  # 5
    (10.6814, 11.90487, None),
    (35.043, 2.0, 1.72916),
    (10.2257, 6.7784, 1.72825),
    (-141.4052, 4.6624, None),
    (-42.6858, 4.009, 1.60311),  # 10
    (-10.1899, 1.4, 1.80518),
    (-30.3384, 2.87862, None),
    (0.0, 8.48326, None),
    (-31.5466, 1.5, 1.801),
    (25.0509, 4.5966, 1.48749),  # 15
    (-31.4552, 0.15, None),
    (49.5784, 3.6959, 1.497),
    (-42.7447, 0.15, None),
    (-415.3378, 5.5499, 1.72916),
    (-22.6252, 30.0, None),  # 20
    (0.0, 4.2, 1.51633),
    (0.0, 2.4997, None),  # 22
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[19:-1])
print(json.dumps(out))
