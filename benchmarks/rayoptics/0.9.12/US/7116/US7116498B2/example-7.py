"""Ultra wide projection lens with a curved mirror, 6.2 mm, F/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (1.82652, 0.0, -5.30977e-08, 0.0, 5.67083e-12, 0.0, -8.3737e-17, 0.0, 0.0),
    3: (-11.94, 4.0629e-07, -4.2942e-08, 3.4459e-12, 1.9956e-12, 0.0, -1.0902e-18, 0.0, -1.4911e-21),
    4: (1.82652, 0.0, -5.30977e-08, 0.0, 5.67083e-12, 0.0, -8.3737e-17, 0.0, 0.0),
    6: (-1.6055, 2.1376e-05, 7.8089e-06, 5.1645e-08, -1.0638e-09, 0.0, 7.5807e-13, 0.0, -8.6442e-15),
    18: (0.0, 0.0, -6.18852e-06, 0.0, -3.23138e-09, 0.0, -5.51008e-11, 0.0, 1.54364e-13),
    25: (1.940023, 0.0, 3.3566e-06, 0.0, 1.70627e-09, 0.0, -6.32274e-12, 0.0, 3.80912e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -185.008, "mirror"),  # 1
    (-267.253, -15.0, 1.49744),
    (-138.885, 15.0, "mirror"),
    (-267.253, 77.611, None),
    (50.86, 2.967, 1.5251),  # 5
    (25.176, 18.562, None),
    (-89.818, 2.318, 1.84666),
    (46.962, 6.873, None),
    (0.0, 75.0, 1.5168),
    (0.0, 0.798, None),  # 10
    (390.748, 28.1, 1.834),
    (-158.706, 8.785, None),
    (67.56, 11.641, 1.834),
    (199.972, 50.481, None),
    (48.484, 2.203, 1.713),  # 15
    (68.276, 0.1, None),
    (0.0, 3.499, None),
    (-1003.771, 5.945, 1.8061),
    (89.902, 2.825, None),
    (-101.483, 2.559, 1.80518),  # 20
    (94.367, 0.507, None),
    (47.471, 8.767, 1.497),
    (-27.544, 0.107, None),
    (-608.795, 2.559, 1.8061),
    (57.288, 25.407, None),  # 25
    (118.211, 8.203, 1.497),
    (-88.317, 0.107, None),
    (124.658, 9.268, 1.497),
    (-70.721, 5.0, None),
    (0.0, 35.5, 1.5168),  # 30
    (0.0, 23.0, 1.84666),
    (0.0, 1.0, 1.4601),
    (0.0, 0.7, 1.5168),
    (0.0, 1.125354, None),  # 34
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
