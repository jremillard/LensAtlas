"""Compact projection lens, 7.2 mm, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.36  # no value depends on it
DISTANCE = 650.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00099869, -0.00089242, 0.00018278, -1.9134e-05),
    2: (0.0, -0.0034793, -0.001303, 0.00046712, -8.2445e-05),
    8: (0.0, -0.0003581, -2.7165e-05, 1.1229e-06, -3.3501e-08),
    9: (0.0, 0.00090945, -3.4104e-05, 8.1759e-07, -2.0735e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.4, 2.85, 1.6318),  # 1
    (-12.16, 0.69, None),
    (0.0, 1.0, None),
    (-2.23, 0.6, 1.8467),
    (-255.53, 0.1, None),  # 5
    (-39.84, 3.26, 1.713),
    (-4.02, 0.1, None),
    (7.13, 3.8, 1.5101),
    (-12.28, 2.18, None),
    (0.0, 6.65, 1.5163),  # 10
    (0.0, 0.0, None),  # 11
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
out["image"] = focus(lens)
print(json.dumps(out))
