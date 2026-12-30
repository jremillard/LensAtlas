"""Wide-angle lens, 7 elements, 18.67301 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.93  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-1.0, -3.3649e-10, 1.0673e-12, -4.292e-15, 2.1357e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (122.8593, 4.2282, 1.48749),  # 1
    (-262.3019, 0.1067, None),
    (81.1405, 1.0, 1.62041),
    (20.1059, 36.8394, None),
    (87.8922, 1.7976, 1.62041),  # 5
    (20.0396, 15.0224, None),
    (0.0, 2.7889, None),
    (-95.535, 5.1866, 1.62588),
    (-25.2952, 40.615, None),
    (47.4412, 5.9983, 1.48749),  # 10
    (-71.9294, 1.0, None),
    (103.7271, 1.4426, 1.76182),
    (25.6401, 1.6215, None),
    (29.6071, 5.868, 1.51742),
    (-76.4578, 1.7885, None),  # 15
    (1415000.0, 0.0, 1001.0),
    (0.0, 2.0, 1.694),
    (0.0, 1.2, None),
    (0.0, 18.5, 1.51633),
    (0.0, 1.0, None),  # 20
    (0.0, 50.5, 1.6968),
    (0.0, 1.4962, None),  # 22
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
out["fg1"] = focal_length(build(ROWS[0:6], first=1))
out["fg2"] = focal_length(build(ROWS[7:22], first=8))
print(json.dumps(out))
