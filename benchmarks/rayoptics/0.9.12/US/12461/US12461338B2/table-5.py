"""Camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.091  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    14: (-0.690747, -0.0019479, 0.000254, -3.13e-05),
    15: (-66.635719, -0.0020887, 0.0006922, -5.23e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.53, 1.65, 1.773),  # 1
    (5.812, 3.116, None),
    (19.6, 1.057, 1.744),
    (3.274, 4.051, None),
    (-5.482, 2.7, 1.593),  # 5
    (-8.819, 0.204, None),
    (6.653, 2.7, 1.808),
    (-19.0, 0.607, None),
    (0.0, 0.0, None),
    (6.319, 1.617, 1.744),  # 10
    (-3.952, 0.0, None),
    (-3.952, 0.7, 1.986),
    (10.239, 1.251, None),
    (5.267, 1.828, 1.583),
    (-11.497, -0.087, None),  # 15
    (0.0, 0.4, 1.517),
    (0.0, 1.5, None),
    (0.0, 0.4, 1.517),
    (0.0, 1.29, None),  # 19
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
