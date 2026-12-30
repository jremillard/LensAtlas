"""Short telephoto relay lens for a grating scale position sensor, 9x. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2  # not given in the patent
EPD = 0.086  # no value depends on it
DISTANCE = 16.995  # of the object

ASPHERES = {  # surface: K, A4, A6
    2: (-0.542929, 4.4947e-06, 4.49161e-08),
    3: (-0.542929, -4.4947e-06, -4.49161e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 2.2, 1.597),  # 1
    (-10.9777919269, 0.805, None),
    (10.9777919269, 2.2, 1.597),
    (0.0, 13.25, None),
    (-5.540166205, 2.0, 1.51),  # 5
    (5.540166205, 3.38, None),
    (-5.540166205, 2.0, 1.51),
    (5.540166205, 11.839, None),  # 8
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
