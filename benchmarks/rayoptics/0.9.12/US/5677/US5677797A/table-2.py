"""Magnifier with relay for a head-worn display, 15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1
EPD = 0.75  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 1.1704e-05, -3.6411e-07, 1.3398e-10, 4.1023e-12, 1.179e-14, -4.1968e-17),
    5: (0.0, 3.0781e-07, 4.4689e-10, 2.3489e-12, 1.7847e-15, -4.0405e-18, 1.4447e-21),
    7: (-3.0, 1.4779e-05, -2.0056e-07, -4.8487e-10, -6.9824e-12, -1.051e-13, -8.4476e-16),
    8: (0.0, 2.075e-06, -1.2019e-06, 4.6685e-09, 7.2707e-11, -3.4242e-13, -1.3501e-14),
    10: (4.9135, -0.00068936, 3.8754e-07, 1.5668e-08, 3.1562e-10, -3.0903e-12, -9.3135e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 20.0, None),  # 1
    (-18.1187, 8.0, 1.491),
    (-14.7612, 64.32226, None),
    (119.263, 5.0, 1.491),
    (-40.9946, 114.3322, None),  # 5
    (15.5581, 11.0, 1.491),
    (-23.5326, 1.38349, None),
    (-24.6896, 2.0, 1.595),
    (-83.0367, 12.84186, None),
    (258.1861, 5.0, 1.491),  # 10
    (-11.3889, 8.7229, None),  # 11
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
