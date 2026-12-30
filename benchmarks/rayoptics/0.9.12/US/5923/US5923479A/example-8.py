"""Wide-angle lens, 9 elements, 18.09953 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.9  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-1.0, -3.4883e-10, 1.1676e-12, -2.048e-15, 1.3357e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (148.2742, 6.0, 1.48749),  # 1
    (-531.9848, 3.5, None),
    (89.5725, 3.0, 1.51633),
    (24.4244, 7.1664, None),
    (-554.3703, 3.5113, 1.62041),  # 5
    (29.8152, 21.9833, None),
    (-484.2359, 6.365, 1.76182),
    (-63.0567, 35.5037, None),
    (0.0, 1.5, None),
    (47.6645, 1.3, 1.7495),  # 10
    (28.2495, 3.2818, None),
    (-95.7621, 6.9451, 1.78472),
    (-72.9705, 8.3344, None),
    (44.3748, 5.2658, 1.48749),
    (-57.8329, 11.4051, None),  # 15
    (45.0036, 1.5, 1.76182),
    (27.9254, 2.4529, None),
    (39.948, 5.2851, 1.48749),
    (-61.0752, 1.2, None),
    (1483000.0, 0.0, 1001.0),  # 20
    (0.0, 2.0, 1.694),
    (0.0, 1.5, None),
    (0.0, 10.0, 1.51633),
    (0.0, 1.0, None),
    (0.0, 50.0, 1.58267),  # 25
    (0.0, 1.5, None),  # 26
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
out["fg1"] = focal_length(build(ROWS[0:8], first=1))
out["fg2"] = focal_length(build(ROWS[9:26], first=10))
print(json.dumps(out))
