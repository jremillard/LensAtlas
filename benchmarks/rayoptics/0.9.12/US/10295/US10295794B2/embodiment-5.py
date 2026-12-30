"""Miniature camera lens, 7 elements, 3.689 mm, f/1.905. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.93648

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.071653, -0.0015377, 0.12843, -0.5018, 1.2666, -1.9563, 1.919, -1.1416, 0.36758, -0.044114),
    3: (-1004.5, -0.097172, 0.36122, -0.94483, 2.4962, -4.944, 6.4636, -5.2603, 2.4555, -0.50797),
    4: (-28.994, -0.11109, 0.39662, -1.6298, 5.726, -13.848, 21.344, -20.171, 10.678, -2.4325),
    5: (1.3655, -0.17602, 0.065385, -0.08265, 0.27684, -0.86918, 1.0974, -0.56854, -0.035523, 0.096576),
    6: (0.0, -0.12364, -0.081861, 0.010958, 0.11, -0.29232, 0.23432, 0.028816, -0.10937, 0.044026),
    7: (-42.351, -0.02182, -0.25683, 0.51658, -1.4143, 3.26, -4.7745, 4.1509, -1.9008, 0.34932),
    8: (-4170.1, 0.044413, -0.078245, 0.03652, -0.015971, 0.01621, -0.0050289, 0.0, 0.0, 0.0),
    9: (20.879, -0.19471, 0.044555, -0.0047036, 0.004871, -0.0041565, 0.0011934, 0.0, 0.0, 0.0),
    10: (0.0, -0.19461, 0.038349, 0.0024668, 0.0060696, -0.00066161, -0.00062954, 0.0, 0.0, 0.0),
    11: (-299.31, -0.15778, 0.094563, -0.074589, 0.085343, -0.057224, 0.019966, -0.0027843, -0.00017825, 6.5587e-05),
    12: (-19.858, 0.15168, -0.3265, 0.41234, -0.35525, 0.18345, -0.054536, 0.0081963, -0.00039698, -9.4781e-06),
    13: (0.0, 0.1453, -0.050153, -0.013366, 0.0078985, -0.00049907, -0.00027487, 4.5831e-05, -2.8038e-06, 3.1957e-07),
    14: (7.5895, -0.17973, 0.12041, -0.038818, 0.0075341, -0.00084509, 5.0678e-05, -5.8387e-06, 1.2119e-07, 1.5095e-07),
    15: (-0.85347, -0.25038, 0.16197, -0.079981, 0.026598, -0.0055926, 0.00069727, -4.4422e-05, 6.6549e-07, 4.396e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.097, 0.255, 1.545),  # 1
    (0.0, 0.23, 1.545),  # 2: stop
    (10.381, 0.054, None),
    (2.625, 0.305, 1.661),
    (1.925, 0.372, None),  # 5
    (-32.08, 0.224, 1.64),
    (-8.783, 0.031, None),
    (-17.662, 1.122, 1.545),
    (-8.336, 0.029, None),
    (19.581, 0.256, 1.64),  # 10
    (5.324, 0.14, None),
    (1.634, 0.526, 1.535),
    (-8.985, 0.469, None),
    (-6.438323093, 0.245, 1.704),
    (2.089290154, 0.219, None),  # 15
    (0.0, 0.11, 1.704),
    (0.0, 0.486, None),  # 17
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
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


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=37.995)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
