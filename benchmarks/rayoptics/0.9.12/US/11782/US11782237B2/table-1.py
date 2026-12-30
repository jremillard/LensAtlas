"""Camera lens, 6 elements, 11.54 mm, f/2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 5.1982

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (-1.3437, -0.0015536, -0.00021814, -5.2204e-05, 1.2918e-05, -2.6322e-06, 1.6917e-07, 0.0, 0.0),
    3: (-2.9453, 0.006321, -0.0017179, 0.00042092, -8.5913e-05, 1.025e-05, -7.0759e-07, 2.3418e-08, 0.0),
    4: (-53.541, -0.0070062, -0.0016288, 0.00057945, -6.2548e-05, 4.5028e-08, 5.3316e-07, -3.086e-08, 0.0),
    5: (-12.605, -0.007059, -0.00040186, 0.00024459, -4.8338e-05, 1.1826e-05, -1.6873e-06, 8.3532e-08, 0.0),
    6: (0.30483, 0.038612, -0.0098656, 0.0026323, -0.00062004, 0.00010376, -9.4894e-06, 3.3123e-07, 0.0),
    7: (-105.0, 0.027458, -0.012052, 0.0037483, -0.00088959, 0.0001424, -1.292e-05, 4.7713e-07, 0.0),
    8: (-2.3143, -0.01086, 0.002315, 0.00077643, -0.00032449, 5.7035e-05, -5.6157e-06, 2.269e-07, 0.0),
    9: (0.589, -0.016647, 0.0056862, -0.00058196, 7.8285e-05, -1.5366e-05, 1.165e-06, -3.3971e-08, 0.0),
    11: (6.4645, -0.0072346, 0.00057069, 0.00021933, -7.0607e-05, 1.2945e-05, -1.302e-06, 3.5595e-08, 0.0),
    12: (-6.7262, 0.0021573, -0.0001875, 0.00033696, -0.00011731, 2.961e-05, -3.7316e-06, 1.7736e-07, 0.0),
    13: (0.67997, -0.0041925, 0.00033408, -3.5891e-05, 2.7299e-06, -1.1609e-07, 2.7001e-09, -2.699e-11, 0.0),
    14: (-32.136, -0.0013375, 6.5269e-05, -2.3302e-06, 3.9282e-08, -2.4623e-10, -2.3444e-12, 6.5758e-14, -4.1038e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -3.68, None),  # 1
    (6.686, 0.869, 1.5444),
    (-9.31, 0.053, None),
    (7.968, 0.37, 1.64),
    (4.177, 0.325, None),  # 5
    (-5.506, 0.326, 1.5444),
    (-18.591, 0.03, None),
    (8.224, 0.345, 1.64),
    (7.443, 1.362, None),
    (0.0, -0.811, None),  # 10: stop
    (7.898, 0.881, 1.5444),
    (-14.125, 6.2, None),
    (-11.627, 2.302, 1.5444),
    (10.005, 0.789, None),  # 14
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
lens = build(ROWS, angle=32.75)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
