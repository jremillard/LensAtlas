"""Wide-angle lens, 5 elements, 1.965 mm, f/2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.885135

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (3.6983, 0.62649, -1.0143, 1.7114, -2.2524, 2.1279, -1.3611, 0.55251, -0.12824, 0.012979),
    3: (29.921, 0.88871, -2.1339, 10.661, -42.501, 116.62, -207.68, 231.79, -147.13, 39.995),
    5: (-15.301, 0.1487, 4.2054, -76.95, 755.31, -4583.8, 17539.0, -41242.0, 54316.0, -30554.0),
    6: (4.2469, -0.31309, 1.2636, -9.0806, 50.036, -181.9, 420.82, -615.32, 514.2, -183.73),
    7: (-90.056, -0.31182, -1.8302, 14.941, -65.343, 174.03, -284.2, 262.14, -120.7, 22.042),
    8: (-0.2193, -0.077675, -1.4616, 9.1521, -32.197, 71.775, -101.66, 88.168, -42.554, 8.7383),
    9: (-37.925, 0.2237, -0.79184, 2.3442, -4.5067, 5.514, -4.2851, 2.0546, -0.5562, 0.064849),
    10: (-2.1399, 0.16291, -0.52666, 0.87923, -0.75896, 0.3878, -0.15505, 0.073011, -0.027113, 0.0041852),
    11: (-2.7999, -0.27268, -0.046819, 0.40332, -0.54714, 0.4094, -0.19602, 0.059482, -0.010185, 0.00073515),
    12: (-3.7531, -0.22973, 0.20753, -0.1362, 0.060201, -0.01789, 0.0034388, -0.00039642, 2.312e-05, -4.0098e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.082, None),  # 1
    (-3.342, 0.333, 1.5444),
    (9.983, 0.749, None),
    (0.0, -0.053, None),  # 4: stop
    (1.931, 0.7, 1.5444),  # 5
    (-2.234, 0.06, None),
    (4.827, 0.225, 1.67),
    (2.409, 0.28, None),
    (-2.388, 0.787, 1.5346),
    (-0.788, 0.048, None),  # 10
    (1.429, 0.475, 1.661),
    (0.661, 0.65, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.382, None),  # 14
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
lens = build(ROWS, angle=61.11)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
