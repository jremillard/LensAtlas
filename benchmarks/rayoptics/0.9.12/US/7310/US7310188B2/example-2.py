"""Projection lens with plastic aspheres, 53 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.1281, -0.21719, 0.19809, -0.10039, 0.0),
    4: (0.0, 0.036669, -0.34079, 0.23257, -0.1809, 0.0),
    8: (0.0, 0.26684, -0.034575, 1.4737, -2.6482, 2.123),
    9: (0.0, 0.29253, 0.14564, 0.77288, -0.87913, 0.87415),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.1328, 0.1233, 1.5502),  # 1
    (1.0733, 0.2381, None),
    (2.2562, 0.1503, 1.51007),
    (1.151, 1.851, None),
    (9.0597, 0.3921, 1.835),  # 5
    (-3.6828, 0.7895, None),
    (0.0, 1.9876, None),
    (-92.0667, 0.1537, 1.51007),
    (-3.9055, 0.1995, None),
    (-2.5272, 0.0498, 1.77164),  # 10
    (1.6638, 0.4407, 1.83498),
    (-2.4943, 0.1135, None),
    (0.0, 1.1026, None),
    (4.6424, 0.3471, 1.69408),
    (-3.9228, 0.5699, None),  # 15
    (0.0, 1.2088, 1.51633),
    (0.0, 0.0, None),  # 17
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
out["image"] = focus(lens)
print(json.dumps(out))
