"""Mirror relay lens, 1:1, for a short projector. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 0.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -1.019789e-06, 1.443295e-10, -7.137023e-15, -3.472316e-18),
    5: (0.0, 4.015744e-07, -2.351044e-11, 3.063089e-14, -4.551714e-18),
    6: (1.59961, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -8.511161e-09, -3.574313e-12, 7.006635e-15, -3.002244e-18),
    8: (1.59961, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 4.015744e-07, -2.351044e-11, 3.063089e-14, -4.551714e-18),
    10: (0.0, -1.019789e-06, 1.443295e-10, -7.137023e-15, -3.472316e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 3.0, None),  # 1
    (0.0, 25.0, 1.5168),
    (0.0, 8.82, None),
    (75.20938, 25.0, 1.5094),
    (-86.4008, 62.953784, None),  # 5
    (-107.9892, 9.557316, 1.5094),
    (-135.20655, -9.557316, "mirror"),
    (-107.9892, -62.953784, None),
    (-86.4008, -25.0, 1.5094),
    (75.20938, -2.441341, None),  # 10
    (0.0, -30.0, 1.7174),
    (0.0, -8.3051, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
