"""Relay module for a rigid endoscope, each half of five parts cemented together, 1:1, F/3.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 1.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -2.693e-06, -1.757e-09, -9.843e-13),
    6: (0.0, 2.693e-06, 1.757e-09, 9.843e-13),
    8: (0.0, -2.693e-06, -1.757e-09, -9.843e-13),
    13: (0.0, 2.693e-06, 1.757e-09, 9.843e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 10.188, 1.807),  # 1
    (-27.271, 3.0, 1.551),
    (0.0, 172.759, 1.813),
    (0.0, 3.0, 1.551),
    (27.271, 10.188, 1.807),  # 5
    (0.0, 1.0, None),
    (0.0, 1.0, None),
    (0.0, 10.188, 1.807),
    (-27.271, 3.0, 1.551),
    (0.0, 172.759, 1.813),  # 10
    (0.0, 3.0, 1.551),
    (27.271, 10.188, 1.807),
    (0.0, 1.0588, None),  # 13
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
