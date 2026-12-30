"""Projection television lens with liquid cooling, 100 mm F/0.99, embodiment 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 864.2991  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.16751, -2.52048e-07, 8.09602e-12, -2.47335e-14, 4.37007e-18),
    2: (0.0, -5.24989e-08, -1.52174e-11, -5.01162e-15, 2.51704e-18),
    5: (-6.99562, -6.05996e-06, 1.7979e-09, -2.98569e-13, -6.6397e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (105.082, 18.25, 1.494),  # 1
    (-368.449, 63.68, None),
    (212.436, 13.8, 1.662),
    (-143.305, 49.91, None),
    (-39.104, 3.56, 1.494),  # 5
    (0.0, 2.78, 1.507),
    (0.0, 6.56, 1.4),
    (0.0, 7.28, 1.507),
    (-2091.731, 0.0, None),  # 9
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
