"""Projection system with three curved mirrors, 7 lenses, f/10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.89  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.9239, 4.588e-08, 6.78e-12, -1.28e-16, -1.31e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (105.62, 6.38, 1.606),  # 1
    (-93.0, 7.5, None),
    (48.16, 3.12, 1.806),
    (28.44, 4.59, None),
    (27.44, 7.23, 1.497),  # 5
    (-26.76, 1.5, 1.883),
    (817.14, 12.69, None),
    (0.0, 6.33, None),
    (-153.86, 4.01, 1.658),
    (-40.38, 1.61, None),  # 10
    (68.81, 7.0, 1.595),
    (-44.47, 6.0, None),
    (-33.38, 2.5, 1.806),
    (-137.88, 199.42, None),
    (-106.16, -167.3, "mirror"),  # 15
    (299.71, 122.01, "mirror"),
    (336.66, -364.2, "mirror"),  # 17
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
