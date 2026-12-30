"""Wide-angle lens, 4 elements, 1.216 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 0.552727

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-13.698, 0.42995, -0.34982, 0.71382, -1.2629, 1.7259, -1.1741, 0.29074),
    3: (-21.149, 13.827, -214.15, 3302.1, -32973.0, 208050.0, -698480.0, 933580.0),
    5: (-104.01, 1.1279, -8.7882, 111.43, -664.65, 444.47, 8837.3, -20164.0),
    6: (-55.171, -10.046, 79.565, -511.95, 2226.7, -5998.6, 8898.1, -5450.5),
    7: (-6.6483, -1.6826, 7.2401, -32.011, 101.51, -190.14, 176.55, -61.788),
    8: (-0.97475, 5.0668, -35.681, 161.42, -467.31, 825.05, -816.34, 349.38),
    9: (-3.3038, -1.549, 6.6562, -13.361, 13.689, -25.311, 47.988, -28.755),
    10: (-4.2379, -0.41328, 1.8587, -2.4766, 0.79714, 1.0163, -0.97743, 0.25158),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.772, None),  # 1
    (1.747, 0.615, 1.67),
    (0.558, 0.157, None),
    (0.0, 0.005, None),  # 4: stop
    (2.425, 0.778, 1.5444),  # 5
    (0.808, 0.04, None),
    (0.342, 0.65, 1.5444),
    (-0.489, 0.148, None),
    (-0.295, 0.657, 1.67),
    (-0.664, 0.3, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.24, None),  # 12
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
lens = build(ROWS, angle=51.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
