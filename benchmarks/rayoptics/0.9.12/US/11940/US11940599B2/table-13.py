"""Telephoto lens, 7 elements, 17 mm, f/2.787. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 6.10186

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.0505, 1.77e-16, -4.51e-16, 4.41e-16, -2.23e-16, 6.48e-17, -1.13e-17, 1.17e-18, -6.62e-20, 1.58e-21),
    5: (51.3, 0.0123, -0.00404, 0.000899, -0.000129, 1.17e-05, -6.51e-07, 2.17e-08, -3.92e-10, 2.94e-12),
    6: (-59.0, 0.00968, -0.00525, 0.0026, -0.0009, 0.000205, -3.04e-05, 2.8e-06, -1.47e-07, 3.37e-09),
    7: (-25.7, 0.00048, 0.00362, 0.00235, -0.0026, 0.000961, -0.00019, 2.16e-05, -1.33e-06, 3.47e-08),
    8: (-13.0, 0.0196, -0.00196, 0.000878, -0.00121, 0.000538, -0.000119, 1.45e-05, -9.34e-07, 2.5e-08),
    9: (5.06, 0.0387, -0.0194, 0.00516, -0.000892, 0.000102, -7.42e-06, 3.3e-07, -8.08e-09, 8.34e-11),
    10: (10.3, -0.00942, 0.00649, -0.00545, 0.00285, -0.000995, 0.000224, -3.08e-05, 2.32e-06, -7.2e-08),
    11: (-35.3, -4.29e-16, 4.44e-15, -1.2e-14, 1.66e-14, -1.32e-14, 6.18e-15, -1.68e-15, 2.45e-16, -1.48e-17),
    12: (0.444, 0.00256, 8.35e-05, 7.86e-06, -4.84e-07, 1.93e-09, 4.07e-10, -1.13e-11, 1.21e-13, -4.8e-16),
    13: (0.441, 0.00174, 4.89e-05, -2.97e-06, 6.05e-08, -6.95e-10, 4.95e-12, -2.21e-14, 7.61e-17, -1.17e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 4.0, 1.722),  # 1
    (0.0, 4.0, 1.722),
    (0.0, 0.5, None),
    (4.4338, 2.0, 1.536),
    (-29.4907, 0.03, None),  # 5
    (95.25, 1.0444, 1.667),
    (-4.0179, 0.1833, None),
    (-2.5361, 0.6087, 1.667),
    (5.8198, 0.4428, None),
    (7.7905, 1.0, 1.667),  # 10
    (-32.3495, 0.8958, None),
    (-3.265, 1.0, 1.536),
    (-4.067, 8.0, None),
    (0.0, 0.21, 1.518),
    (0.0, 1.6172, None),  # 15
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
lens = build(ROWS, angle=8.633)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
