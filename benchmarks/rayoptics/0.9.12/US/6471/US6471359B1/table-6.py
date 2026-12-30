"""Wide projection lens for a flat television, 11.555 mm, field 79.6 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.58  # no value depends on it
DISTANCE = 540.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.708866, -5.62408e-07, 1.86508e-09, -6.74529e-13, 3.91593e-17),
    2: (-0.032907, -1.77723e-06, 1.36099e-09, 1.9346e-12, -1.94373e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (73.54647, 5.0, 1.492),  # 1
    (37.99018, 17.0, None),
    (0.0, 6.665098, None),
    (157.39258, 5.0, 1.755199),
    (32.58464, 13.0, None),  # 5
    (-160.0, 5.0, 1.563839),
    (160.0, 5.0, None),
    (-133.5341, 13.0, 1.60342),
    (-29.38839, 4.0, 1.744002),
    (-105.37172, 11.0, None),  # 10
    (451.49177, 12.0, 1.60342),
    (-80.15704, 150.0, None),
    (0.0, 26.066, None),
    (816.98841, 3.0, 1.716998),
    (24.30254, 10.0, 1.755199),  # 15
    (-164.10964, 8.813891, None),
    (103.71281, 10.0, 1.487489),
    (-29.27867, 2.2, 1.755198),
    (40.82757, 8.486305, 1.487489),
    (-114.8373, 0.1, None),  # 20
    (67.53347, 11.0, 1.60311),
    (-59.13659, 15.0, None),
    (0.0, 1.0, 1.516798),
    (0.0, 1.5, None),
    (0.0, 28.8, 1.647689),  # 25
    (0.0, 25.9, 1.846682),
    (0.0, 0.7, 1.516798),
    (0.0, 5.0, None),
    (0.0, 1.1, 1.516798),
    (0.0, 0.0, None),  # 30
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
