"""Camera module lens, 3 elements, 4 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (5.929735, -0.02859071, 0.01046176, -0.09219272, 0.06782276),
    3: (-2.36003, -0.0443152, -0.02603456, 0.01730786, -0.006694795),
    4: (-15.38654, -0.01413687, -0.008950297, 0.004501324, -0.0004155513),
    5: (-3.993883, -0.01153873, 0.008889962, -0.005586444, 0.0009309323),
    6: (0.0, -0.04418279, 0.03261525, -0.009287161, 0.0009445557),
    7: (-0.5831106, 0.009874002, -0.007137743, 0.005355318, -0.0006681037),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.12, None),  # 1
    (-3.211, 1.4696, 1.49),
    (-0.988, 0.2415, None),
    (16.263, 0.966, 1.58),
    (0.993, 0.5, None),  # 5
    (3.781, 1.46, 1.49),
    (-2.282, 0.0, None),
    (0.0, 1.95, 1.52),
    (0.0, 1.3624, None),  # 9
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f_element1"] = focal_length(build(ROWS[1:3], first=2))
out["f_element2"] = focal_length(build(ROWS[3:5], first=4))
out["f_element3"] = focal_length(build(ROWS[5:7], first=6))
print(json.dumps(out))
