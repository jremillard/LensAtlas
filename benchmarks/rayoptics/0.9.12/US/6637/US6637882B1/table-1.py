"""Eye viewing device for the retina, illumination system. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it
DISTANCE = 4.656  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-3.224406, 0.0, 0.0, 0.0, 0.0),
    6: (-2.037497, 0.0, 0.0, 0.0, 0.0),
    11: (-2.42796, -0.000246, 5.3906e-07, 5.1989e-09, -2.8038e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.0, 1.523),  # 1
    (0.0, 6.12, None),
    (0.0, 1.0, 1.523),
    (0.0, 4.8, None),
    (10.213177, 6.0, 1.4917),  # 5
    (-11.362687, 24.63, None),
    (0.0, 0.28, 1.5),
    (0.0, 12.62, None),
    (0.0, 46.6, None),
    (-46.5, 9.5, 1.4917),  # 10
    (-8.509, 26.5, None),  # 11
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
