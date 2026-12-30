"""Relay module for a rigid endoscope, each half of five parts cemented, flat ends, 1:1, F/3.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 14.312  # of the object
OBJECT_INDEX = 1.761

ASPHERES = {  # surface: K, A4, A6
    1: (-0.5748, 6.755e-06, 1.104e-09),
    4: (-0.5748, -6.755e-06, -1.104e-09),
    6: (-0.5748, 6.755e-06, 1.104e-09),
    9: (-0.5748, -6.755e-06, -1.104e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-23.358, 3.0, 1.578),  # 1
    (102.675, 165.773, 1.723),
    (-102.675, 3.0, 1.578),
    (23.358, 14.312, 1.761),
    (0.0, 14.312, 1.761),  # 5
    (-23.358, 3.0, 1.578),
    (102.675, 165.773, 1.723),
    (-102.675, 3.0, 1.578),
    (23.358, 14.312, 1.761),  # 9
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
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
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["bf"] = focus(lens)
print(json.dumps(out))
