"""Wide-angle lens, 4 elements, 3.13 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.0003528, 2.507e-06, -3.053e-08, -1.32e-09, 0.0),
    2: (0.0, 0.005781, -9.955e-05, 1.217e-05, 8.349e-06, 1.168e-09),
    3: (0.0, 0.0007208, -0.0006424, 0.0, 0.0, 0.0),
    4: (0.0, 0.009683, 0.008629, 0.0, 0.0, 0.0),
    5: (0.0, 0.01927, 0.01505, 0.0, 0.0, 0.0),
    6: (-42.26, 0.0186, 0.005481, 0.0, 0.0, 0.0),
    8: (0.0, -0.008159, 0.006618, 0.0, 0.0, 0.0),
    9: (0.0, -0.02319, 0.01532, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (77.022, 0.9, 1.544),  # 1
    (36.316, 2.15, None),
    (-13.337, 1.0, 1.544),
    (-7.152, 0.09, None),
    (14.685, 1.0, 1.636),  # 5
    (-37.79, 0.35, None),
    (0.0, 0.5, None),
    (3.751, 0.85, 1.544),
    (-4.549, 2.48, None),  # 9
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
