"""Blue-laser disc optics with beam expander, NA 0.85, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 405.0  # nm
STOP = 1  # not given in the patent
EPD = 0.074  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    6: (-0.699712, 0.0166009, 0.00209051, 0.00157932, 0.000212509, -0.000344184, 1.19417e-05, 5.77745e-05, 4.09189e-05, -2.57292e-05),
    7: (-20.033672, 0.331327, -0.881378, 0.965015, -0.412771, -0.000252257, -1.10756e-10, -1.68921e-11, -2.5303e-12, -3.70376e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-20.486, 0.8, 1.91409),  # 1
    (14.729, 1.0, None),
    (26.278, 1.2, 1.50717),
    (-7.04, 1.0, None),
    (0.0, 0.0, None),  # 5
    (1.225, 2.845, 1.52524),
    (-0.763, 0.292, None),
    (0.0, 0.1, 1.61949),  # 8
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
out["f_obj"] = focal_length(build(ROWS[5:7], first=6))
out["f_neg"] = focal_length(build(ROWS[0:2], first=1))
out["f_pos"] = focal_length(build(ROWS[2:4], first=3))
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))
