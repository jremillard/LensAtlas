"""Lens for a wide band infrared camera, 5 elements, 45 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A6
    8: (-0.540489, -9.00348e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (70.13469, 10.361491, 2.25231),  # 1
    (428.74807, 8.75363, None),
    (-74.84234, 7.0, 2.5142),
    (1119.61689, 9.722352, None),
    (-55.63345, 7.0, 1.675088),  # 5
    (-80.09188, 1.862852, None),
    (-156.21943, 10.699702, 2.25231),
    (-61.1013, 1.277404, None),
    (54.69909, 8.092913, 2.25231),
    (164.07333, 6.697354, None),  # 10
    (0.0, 3.0, 2.25231),
    (0.0, 4.0, None),
    (0.0, 3.0, 2.25231),
    (0.0, 3.9, None),
    (0.0, 19.1, None),  # 15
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
