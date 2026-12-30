"""Camera lens, 7 elements, 28.8 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (3.4096, -0.00024743, -8.4278e-07, -4.4788e-08, 5.6849e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-16.781, 0.9, 1.64019),  # 1
    (53.983, 0.1, None),
    (13.909, 3.18, 1.834),
    (-12.759, 0.8, 1.77121),
    (-42.16, 0.8, None),  # 5
    (0.0, 2.59, None),
    (-10.354, 0.8, 1.56606),
    (-27.026, 0.1, None),
    (25.935, 3.51, 1.834),
    (-7.498, 0.8, 1.7144),  # 10
    (-42.443, 1.21, None),
    (-17.345, 1.0, 1.5416),
    (146.562, 20.330127, None),  # 13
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
