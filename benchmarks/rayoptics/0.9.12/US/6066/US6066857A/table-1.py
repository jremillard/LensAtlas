"""Plastic lens of a hand-held code reader, 5 elements, 14 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.7  # no value depends on it
DISTANCE = 42.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.0001602096, -8.809186e-07, 6.144941e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.524, 1.590087),  # 1
    (0.0, 16.3, None),
    (-79.8, 2.2, 1.590087),
    (-14.42, 8.28, None),
    (-8.98, 2.0, 1.590087),  # 5
    (3.67, 0.355, None),
    (6.8, 2.2, 1.493795),
    (-10.06, 0.85, None),
    (-117.0, 1.8, 1.493795),
    (-4.5, 0.6, None),  # 10
    (0.0, 0.45, None),
    (0.0, 1.524, 1.590087),
    (0.0, 11.856, None),
    (0.0, 1.0, 1.518721),
    (0.0, 0.5, None),  # 15
    (0.0, 0.8, 1.518721),
    (0.0, 1.1, None),  # 17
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
