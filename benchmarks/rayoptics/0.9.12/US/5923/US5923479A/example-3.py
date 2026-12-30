"""Wide-angle lens, 10 elements, 19.9927 mm, f/4.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (-1.0, -3.1088e-10, -3.8518e-13, 3.1844e-15, -6.5823e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (104.6111, 3.4547, 1.6935),  # 1
    (1282.1286, 2.9558, None),
    (52.048, 1.0022, 1.744),
    (20.4865, 4.9718, None),
    (60.7226, 1.8473, 1.7),  # 5
    (20.1417, 20.8297, None),
    (118.2838, 2.2004, 1.74),
    (-63.1628, 13.3483, None),
    (0.0, 2.2723, None),
    (180.4982, 0.8, 1.744),  # 10
    (19.9711, 1.5059, None),
    (22.1647, 2.0, 1.74),
    (32.5331, 2.6506, None),
    (-128.7956, 4.0067, 1.51633),
    (-21.6087, 26.3204, None),  # 15
    (-82.9637, 3.7, 1.69895),
    (49.7512, 0.3108, None),
    (50.1755, 10.5843, 1.48749),
    (-27.387, 2.1478, None),
    (52.3231, 4.7606, 1.51742),  # 20
    (-198.4388, 2.6832, None),
    (1506000.0, 0.0, 1001.0),
    (0.0, 2.0, 1.694),
    (0.0, 1.6247, None),
    (0.0, 18.5, 1.51633),  # 25
    (0.0, 1.0, None),
    (0.0, 50.5, 1.6968),
    (0.0, 1.5001, None),  # 28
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
out["fg2"] = focal_length(build(ROWS[9:28], first=10))
print(json.dumps(out))
