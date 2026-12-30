"""Wide projection lens for a liquid crystal television, 21.7 mm, table 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 555.0  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.91069, 9.921107e-06, -9.719141e-09, 6.886507e-12, -2.390934e-15),
    2: (0.5, 1.070129e-05, -1.190249e-08, 4.450229e-12, -2.351065e-15),
    18: (-32.4986, -1.806376e-05, -2.075073e-08, 1.004275e-10, -8.048705e-14),
    19: (1.158486, 1.009448e-05, -1.027012e-08, 5.664122e-11, -3.051688e-14),
    20: (4.133819, 3.374035e-05, -2.746039e-08, 3.157388e-12, 1.159482e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (63.775, 4.55, 1.49291),  # 1
    (39.746, 10.143, None),
    (70.0, 3.0, 1.51827),
    (24.5, 5.7, None),
    (34.0, 3.0, 1.51827),  # 5
    (21.3, 13.3, None),
    (-340.06, 2.7, 1.51827),
    (480.0, 6.69, None),
    (46.195, 5.7, 1.81087),
    (-180.0, 3.4, None),  # 10
    (-79.102, 3.5, 1.83853),
    (-42.089, 8.711, None),
    (-30.0, 3.0, 1.85306),
    (31.07, 17.0, 1.6991),
    (-45.587, 2.66, None),  # 15
    (51.378, 16.0, 1.62229),
    (-87.592, 12.604, None),
    (175.0, 5.7, 1.49291),
    (-41.494, 6.9564, None),
    (-70.0, 4.6, 1.49291),  # 20
    (500.0, 0.0, 1.44671),
    (0.0, 8.0, 1.44671),
    (0.0, 1.6, 1.51827),
    (0.0, 6.0, 1.44671),
    (0.0, 4.1, 1.46579),  # 25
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
