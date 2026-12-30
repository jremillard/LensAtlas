"""Wide-angle lens, 4 elements, 1.429 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 0.649545

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (44.977, 0.41408, -0.13888, -0.9279, 3.5145, -6.4819, 7.2107, -4.848, 1.8148, -0.29005),
    3: (17.651, 0.6, 0.81925, -7.0663, 9.0283, 97.309, -507.78, 1087.4, -1117.9, 447.91),
    5: (93.149, -0.59616, 5.1958, -140.84, 1661.2, -10384.0, 24710.0, 49075.0, -379310.0, 585220.0),
    6: (-239.41, -1.1651, -2.2039, 55.324, -564.76, 3296.7, -11869.0, 25852.0, -31209.0, 15972.0),
    7: (-6.5256, -0.24566, 0.4126, -0.2015, -6.587, 26.909, -54.341, 63.242, -39.27, 9.9555),
    8: (-1.8564, 1.19, -5.0444, 17.113, -44.094, 77.994, -92.523, 70.949, -31.892, 6.3976),
    9: (33.343, 0.52193, -4.7314, 12.792, -19.994, 11.315, 13.496, -26.586, 16.488, -3.6798),
    10: (-1.1202, -0.79908, 0.39634, 0.55918, -1.6419, 1.9237, -1.2585, 0.47459, -0.096312, 0.0081393),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.968, None),  # 1
    (-8.838, 0.403, 1.5444),
    (4.017, 0.565, None),
    (0.0, 0.099, None),  # 4: stop
    (-10.801, 0.51, 1.5444),  # 5
    (-11.939, 0.102, None),
    (1.231, 0.915, 1.5444),
    (-0.726, 0.183, None),
    (6.418, 0.283, 1.67),
    (0.803, 0.322, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.437, None),  # 12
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
