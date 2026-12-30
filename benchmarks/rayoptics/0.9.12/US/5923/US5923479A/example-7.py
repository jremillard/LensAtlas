"""Wide-angle lens, 8 elements, 17.9036 mm, f/2.8. RayOptics 0.9.12.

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
    18: (-1.0, -2.3963e-10, 1.1382e-13, -6.2685e-17, 1.2423e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (96.3421, 10.0, 1.48749),  # 1
    (-6242.3757, 4.0, None),
    (66.8152, 4.0, 1.62041),
    (22.7627, 8.3857, None),
    (-2437.7114, 1.2, 1.62041),  # 5
    (26.0886, 31.012, None),
    (290.8099, 4.8634, 1.76182),
    (-71.7994, 18.0538, None),
    (0.0, 2.0102, None),
    (31.9519, 1.8011, 1.72),  # 10
    (21.9036, 17.0037, None),
    (42.5728, 13.3054, 1.48749),
    (-45.4334, 1.001, None),
    (47.3546, 1.2, 1.76182),
    (26.4927, 1.9232, None),  # 15
    (36.7707, 6.3849, 1.48749),
    (-61.1527, 1.5, None),
    (1699000.0, 0.0, 1001.0),
    (0.0, 2.0, 1.694),
    (0.0, 1.5015, None),  # 20
    (0.0, 10.0, 1.51633),
    (0.0, 1.0, None),
    (0.0, 50.0, 1.58267),
    (0.0, 1.5167, None),  # 24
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
out["fg2"] = focal_length(build(ROWS[9:24], first=10))
print(json.dumps(out))
