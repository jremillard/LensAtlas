"""Optical disc lens or collimator, 3 elements, 3.7663 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 635000.0  # nm
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.46139, 0.0023403, -0.0039142, 0.0020874, -0.00024172, 0.0, -4.541e-05, 0.0, 4.608e-06),
    3: (-0.83962, 0.0, 0.0044559, 0.0, 0.0002384, 0.0, 6.6596e-06, 0.0, -7.7995e-06),
    4: (-17.696, 0.0, 0.009968, 0.0, -0.0044437, 0.0, 0.00092652, 0.0, -8.1284e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (92.531, 1.7, 1.49005),  # 1
    (-13.265, 5.0, None),
    (2.062, 2.6, 1.49005),
    (-5.078, 1.61, None),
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
