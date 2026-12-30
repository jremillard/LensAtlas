"""Projection lens, 8 elements, 22.93 mm, f/3.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 230.5  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 8.5534e-06, -4.2123e-09, 3.1603e-12),
    2: (0.0, 6.5891e-06, -7.3674e-09, 2.4265e-12),
    5: (0.0, -1.0243e-05, -2.8012e-08, 1.1311e-10),
    6: (0.0, 4.1735e-06, 3.7607e-09, 1.1348e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (96.6983, 7.0, 1.49084),  # 1
    (98.0, 5.0, None),
    (179.0926, 2.0, 1.516799),
    (21.0544, 58.0, None),
    (-32.9281, 5.0, 1.49084),  # 5
    (-30.0, 6.0, None),
    (-413.4146, 15.0, 1.612716),
    (-30.4879, 5.0, None),
    (86.3419, 2.0, 1.755204),
    (33.0, 7.0, 1.612716),  # 10
    (51.6689, 5.0, None),
    (56.5014, 15.0, 1.612716),
    (-37.0, 2.0, 1.755204),
    (-155.2089, 6.0, None),
    (0.0, 40.0, 1.620046),  # 15
    (0.0, 9.3004, None),  # 16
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
out["img"] = focus(lens)
print(json.dumps(out))
