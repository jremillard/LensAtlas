"""Compact projection lens f/1.51, 11 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.57  # no value depends on it
DISTANCE = 554.5  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (1.198, -0.000207372, 2.905334e-06, -3.700038e-07, 7.6212144e-09, -8.635933e-12, 9.958937e-13),
    9: (1.198, 4.274991e-05, -7.138982e-06, 2.373235e-07, -1.047015e-08, 1.56721e-10, 1.446977e-12),
    10: (-76.0, 0.0001698438, -1.482288e-05, 5.716697e-07, -2.080512e-08, 4.633158e-10, -3.679977e-12),
    11: (-11.953, -0.0020821456, 0.00035165299, -2.94421e-05, 1.3350247e-06, -3.1413165e-08, 3.0056713e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.645, 2.8, 1.8348),  # 1
    (185.8313, 0.8, 1.48749),
    (3.6343, 2.0, None),
    (0.0, 1.65, None),
    (-4.8128, 0.6, 1.84665),  # 5
    (13.54, 3.8, 1.88299),
    (-7.1681, 0.3, None),
    (18.2242, 3.8, 1.49167),
    (-13.149, 2.869636, None),
    (49.1676, 12.0, 1.4948),  # 10
    (-7.8868, 1.81, None),
    (0.0, 0.63, 1.51633),
    (0.0, 0.0, None),  # 13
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
out["image"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
