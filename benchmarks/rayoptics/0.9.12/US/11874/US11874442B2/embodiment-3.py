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
    2: (10.933, 0.56455, -0.97658, 1.7156, -2.2541, 2.126, -1.3619, 0.55188, -0.12821, 0.01314),
    3: (15.748, 0.88432, -2.4582, 11.143, -42.338, 116.53, -208.15, 231.66, -147.15, 40.371),
    5: (-14.613, 0.10254, 4.0839, -76.995, 755.4, -4583.5, 17538.0, -41242.0, 54318.0, -30546.0),
    6: (6.3638, -0.3218, 1.1547, -9.2596, 49.957, -181.79, 421.08, -614.87, 514.27, -184.71),
    7: (-82.252, -0.32714, -1.8843, 14.858, -65.232, 174.25, -284.0, 262.08, -120.74, 21.673),
    8: (-1.6863, -0.091663, -1.4636, 9.1554, -32.193, 71.775, -101.66, 88.17, -42.551, 8.7328),
    9: (-17.289, 0.26616, -0.79402, 2.333, -4.5101, 5.5147, -4.2837, 2.0561, -0.55585, 0.063992),
    10: (-2.2238, 0.14839, -0.5205, 0.8825, -0.7583, 0.38685, -0.15571, 0.072623, -0.027218, 0.0043361),
    11: (-2.4937, -0.26553, -0.046691, 0.40222, -0.54748, 0.40931, -0.19602, 0.059484, -0.010181, 0.00073571),
    12: (-3.5146, -0.23034, 0.20808, -0.13641, 0.060198, -0.017885, 0.0034399, -0.00039629, 2.3101e-05, -4.0868e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.117, None),  # 1
    (-6.121, 0.295, 1.5444),
    (5.163, 0.822, None),
    (0.0, -0.04, None),  # 4: stop
    (2.145, 0.624, 1.5444),  # 5
    (-3.081, 0.185, None),
    (5.526, 0.225, 1.67),
    (3.201, 0.187, None),
    (-4.516, 0.877, 1.5346),
    (-0.777, 0.087, None),  # 10
    (1.567, 0.416, 1.661),
    (0.654, 0.65, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.349, None),  # 14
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
lens = build(ROWS, angle=61.08)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
