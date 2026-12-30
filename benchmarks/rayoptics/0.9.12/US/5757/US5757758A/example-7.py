"""Optical disc lens or collimator, 3 elements, 4.0507 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 635000.0  # nm
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-4.5063, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.80094, 0.0, 3.45e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.75, -0.0025458, 0.0095788, -0.00092962, -0.00034608, 0.0, 0.0003447, 0.0, -2.2401e-05),
    4: (-22.576, 0.00091968, 0.022135, -0.0051943, -0.0037996, 0.0, 0.0012559, 0.0, -0.00022579),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.437, 2.0, 1.49005),  # 1
    (-12.283, 5.0, None),
    (1.949, 2.6, 1.49005),
    (-6.451, 1.24, None),
    (0.0, 0.6, 1.58),  # 5
    (0.0, 0.0, None),  # 6
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
out["f12"] = focal_length(build(ROWS[0:2], first=1))
out["f34"] = focal_length(build(ROWS[2:4], first=3))
print(json.dumps(out))
