"""Document scanner lens, 6 elements, 26.319 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 281.99  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -8.71348e-05, -2.9716e-10, -9.69017e-08, 1.65982e-09),
    12: (0.0, -6.86305e-05, 2.14873e-07, -6.35582e-10, 1.04937e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.614, 2.882, 1.6779),  # 1
    (-21.393, 1.5, 1.6541),
    (10.964, 0.248, None),
    (0.0, 1.5, None),
    (-40.0, 2.287, 1.6541),  # 5
    (-747.318, 0.2, None),
    (26.343, 4.377, 1.618),
    (-12.121, 4.0, None),
    (-10.099, 1.5, 1.6141),
    (-20.341, 14.332, None),  # 10
    (-15.95, 2.173, 1.5286),
    (-200.0, 1.698, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
