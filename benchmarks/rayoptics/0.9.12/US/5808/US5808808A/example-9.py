"""Wide-angle lens, 4 elements, 21.1 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.4559e-05, -5.7885e-08, 1.1807e-10, -8.9517e-14),
    2: (0.0, 2.2572e-05, 3.0307e-07, -5.2885e-09, 2.5601e-11),
    6: (-98.2562, 2.7067e-05, 1.5532e-06, -9.3752e-09, 1.2544e-10),
    7: (0.0, -0.00013304, -2.2163e-06, 4.9802e-08, -1.2215e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (38.286, 7.893, 1.497),  # 1
    (12.2307, 24.02, None),
    (0.0, 0.9, None),
    (12.5107, 8.672, 1.6516),
    (-9.491, 1.0, 1.62364),  # 5
    (-56.0766, 6.636, None),
    (-14.8521, 8.879, 1.80518),
    (-32.76, 12.049735, None),  # 8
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
