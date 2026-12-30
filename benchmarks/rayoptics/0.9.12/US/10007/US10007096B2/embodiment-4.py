"""Infrared lens, 3 elements, 1.11 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.055  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.068165, -0.092855, -1.73, -11.434, 310.5, -2334.9, 5032.4),
    4: (-66.204, -0.39781, -0.95082, 7.3878, 2.234, -161.6, 342.73),
    5: (-0.55086, 2.8075, -14.38, 134.82, -353.46, 325.16, -13.212),
    6: (-1.6842, -0.4237, 2.6819, 8.1475, -80.008, 494.79, -884.79),
    7: (-10.036, 2.1256, -20.101, 117.89, -492.89, 1150.1, -1212.3),
    8: (-6.3872, -0.21, 0.54441, -5.4072, -5.1579, 30.434, -29.698),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.0, 0.0, None),
    (0.848, 0.364, 1.535),
    (-13.555, 0.173, None),
    (-0.416, 0.234, 1.6115),  # 5
    (-0.445, 0.03, None),
    (0.612, 0.236, 1.6115),
    (0.625, 0.358, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.131, None),  # 10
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
