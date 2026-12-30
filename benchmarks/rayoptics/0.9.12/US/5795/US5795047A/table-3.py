"""Projection lens with a very long back focus, 78.344 mm, F/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 3049.85  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-7.24454, 4.56346e-07, -8.9055e-11, 7.88822e-15, -1.62184e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (238.4, 3.0, 1.51825),  # 1
    (77.215, 10.0, None),
    (947.809, 3.0, 1.59143),
    (106.298, 29.02, None),
    (180.157, 11.0, 1.79191),  # 5
    (-160.423, 2.87, None),
    (-201.45, 2.5, 1.59143),
    (95.543, 150.78, None),
    (-155.784, 2.0, 1.79191),
    (1482.417, 8.5, 1.51825),  # 10
    (-129.924, 0.4, None),
    (-454.418, 6.7, 1.51825),
    (-152.184, 0.2, None),
    (231.664, 8.6, 1.51825),
    (-253.481, 237.0, None),  # 15
    (114.813, 12.0, 1.49383),
    (0.0, 0.2, 1.4),
    (0.0, 2.0, 1.51825),
    (0.0, 109.0, 1.4415),
    (0.0, 2.0, 1.51825),  # 20
    (0.0, 12.0, None),
    (0.0, 2.2, 1.51825),
    (0.0, 0.0, None),  # 23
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
