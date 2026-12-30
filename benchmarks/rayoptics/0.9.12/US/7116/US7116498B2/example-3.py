"""Ultra wide projection lens with a curved mirror, 3.75 mm, F/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-5.36319, 0.0, 0.0, 0.0, 0.0),
    3: (-6.48508, 2.0023e-10, 5.7801e-15, -8.15674e-20, 3.33126e-25),
    4: (-5.36319, 0.0, 0.0, 0.0, 0.0),
    8: (-0.64048, 2.27246e-06, -1.05266e-09, 1.78691e-12, -1.02877e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -70.0, "mirror"),  # 1
    (-284.477, -15.0, 1.5251),
    (-155.966, 15.0, "mirror"),
    (-284.477, 284.228, None),
    (80.393, 25.553, 1.8088),  # 5
    (63.116, 5.387, None),
    (88.008, 8.0, 1.5251),
    (28.726, 24.884, None),
    (-57.864, 4.265, 1.7986),
    (114.962, 12.058, None),  # 10
    (-88.666, 14.704, 1.74803),
    (-76.468, 8.148, None),
    (377.996, 15.75, 1.66051),
    (-86.287, 0.48, None),
    (77.164, 16.8, 1.80338),  # 15
    (203.307, 11.248, None),
    (-606.795, 10.241, 1.6926),
    (62.373, 5.648, None),
    (83.384, 26.116, 1.50225),
    (-131.79, 45.778, None),  # 20
    (0.0, 4.107, None),
    (76.485, 3.227, 1.79798),
    (629.432, 5.795, None),
    (-151.115, 2.559, 1.67012),
    (45.1, 4.314, None),  # 25
    (624.5, 8.767, 1.497),
    (-21.779, 0.5, None),
    (-21.91, 2.559, 1.8061),
    (-40.996, 15.533, None),
    (251.996, 8.203, 1.497),  # 30
    (-64.418, 0.107, None),
    (84.897, 9.268, 1.497),
    (-89.681, 12.0, None),
    (0.0, 27.0, 1.84666),
    (0.0, 21.0, 1.84666),  # 35
    (0.0, 2.0, 1.5168),
    (0.0, 0.8710166, None),  # 37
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
