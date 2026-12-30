"""Camera lens, 6 elements, 29.011 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    5: (0.0, -0.000305557335, -2.89028875e-05, -0.000101206948, 2.19702791e-05, -1.37990575e-05, 6.4452398e-06, -1.39791401e-06, 1.09741262e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.3821, 3.3, 1.882997),  # 1
    (-27.1565, 0.81, 1.755199),
    (25.0807, 2.5, None),
    (0.0, 3.08, None),
    (-18.0434, 1.2, 1.519992),  # 5
    (-134.7771, 1.19, None),
    (-36.4424, 3.2, 1.882997),
    (-9.8999, 2.16, None),
    (-10.2506, 0.85, 1.761821),
    (145.041, 2.87, None),  # 10
    (39.7785, 4.86, 1.834807),
    (-51.6599, 2.5, None),
    (0.0, 2.8, 1.55),
    (0.0, 6.187629, None),  # 14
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
