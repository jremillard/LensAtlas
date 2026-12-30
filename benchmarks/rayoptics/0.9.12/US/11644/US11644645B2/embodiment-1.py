"""Wide-angle lens, 4 elements, 1.401 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 0.636818

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-74.673, 0.81623, -1.1771, -0.19339, 11.783, -43.232, 82.895, -91.095, 54.167, -13.507),
    3: (11.378, 1.3775, -3.9706, 22.027, 13.342, -1303.9, 10010.0, -35793.0, 63759.0, -45518.0),
    5: (45.576, -0.12847, -6.084, 127.04, -1565.3, 7295.7, 30554.0, -529620.0, 2335200.0, -3556800.0),
    6: (-99.89, -1.7148, 4.3628, -7.6608, -39.19, 322.32, -1064.5, 1923.7, -1859.1, 752.82),
    7: (-6.4493, -0.52258, 2.9377, -16.561, 58.898, -134.91, 162.53, -36.228, -126.14, 96.534),
    8: (-1.4764, 1.5239, -6.8957, 23.827, -65.769, 130.08, -175.5, 152.37, -76.496, 16.843),
    9: (-2.4078, -0.36905, -1.9276, 4.9025, -8.981, 14.84, -17.728, 13.358, -5.6437, 1.0173),
    10: (-4.6973, -0.28394, -0.42564, 1.672, -2.589, 2.4468, -1.4869, 0.56459, -0.12165, 0.011333),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.793, None),  # 1
    (-7.178, 0.304, 1.5346),
    (2.432, 0.489, None),
    (0.0, 0.009, None),  # 4: stop
    (3.243, 0.898, 1.5346),  # 5
    (3.803, 0.069, None),
    (0.902, 0.899, 1.5346),
    (-0.776, 0.03, None),
    (2.035, 0.336, 1.67),
    (0.6, 0.318, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.459, None),  # 12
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
lens = build(ROWS, angle=57.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
