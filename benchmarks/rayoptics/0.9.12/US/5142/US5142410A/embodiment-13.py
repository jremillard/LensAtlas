"""Relay lens of an endoscope, 1:1, NA 0.1, two cemented rods. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 10.0  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 1.7165e-05, 4.0402e-07),
    4: (0.0, -1.7165e-05, -4.0402e-07),
    5: (0.0, 1.7165e-05, 4.0402e-07),
    8: (0.0, -1.7165e-05, -4.0402e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.9086, 1.0, 1.72825),  # 1
    (6.4145, 28.0, 1.58144),
    (-6.4145, 1.0, 1.72825),
    (-13.9086, 20.0, None),
    (13.9086, 1.0, 1.72825),  # 5
    (6.4145, 28.0, 1.58144),
    (-6.4145, 1.0, 1.72825),
    (-13.9086, 10.0, None),  # 8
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
out["image"] = focus(lens)
print(json.dumps(out))
