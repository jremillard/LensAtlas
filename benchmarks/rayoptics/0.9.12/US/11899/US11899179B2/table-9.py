"""Wide-angle lens, 6 elements, 4.24 mm, f/2.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.43982

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-99.0, 0.0015574, -8.8113e-05, 3.1324e-06, -6.8182e-08, 8.9365e-10, -6.5157e-12, 2.0322e-14),
    2: (-1.1623, 0.006792, -0.00098959, 0.00028064, -5.6756e-05, 6.4112e-06, -3.631e-07, 7.9071e-09),
    3: (1.1923, 0.005677, 1.2126e-05, 0.00035324, -0.00023332, 6.457e-05, -8.9495e-06, 4.5736e-07),
    4: (1.5475, 0.015809, 0.0021213, 0.00094017, -0.0014197, 0.00084181, -0.00022513, 2.1806e-05),
    6: (9.7713, 0.00011007, 0.016933, -0.040154, 0.053487, -0.039543, 0.015168, -0.0023459),
    7: (-1.7159, -0.0043795, 0.0011356, 1.493e-05, -0.00015204, 6.7403e-05, -1.1572e-05, 7.5241e-07),
    8: (-0.4628, -0.0046497, 0.0011123, -0.00017802, 1.8526e-05, -1.2292e-06, 4.9647e-08, -1.0041e-09),
    9: (-0.2337, -0.010755, 0.0024668, -0.00028489, 1.6847e-05, -6.3743e-07, 2.5926e-08, -7.6492e-10),
    10: (-3.7765, -0.0047673, 0.00060862, -0.00010282, 2.2972e-07, 5.3412e-07, -2.3589e-08, 2.9492e-10),
    11: (7.7413, -0.0022103, 0.00041614, -0.00010104, 1.0553e-05, -5.7521e-07, 1.6189e-08, -1.8751e-10),
    12: (-0.6444, -0.01422, 0.0011562, -6.8399e-05, 2.7882e-06, -7.2638e-08, 1.0529e-09, -6.3664e-12),
    13: (-0.5571, -0.0062637, 0.00023216, -3.8384e-06, -2.6852e-07, 1.7155e-08, -3.9148e-10, 3.2518e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-16.295, 2.1798, 1.54),  # 1
    (4.3177, 1.988, None),
    (4.9971, 1.092, 1.65),
    (4.5597, 1.3715, None),
    (0.0, -0.0852, None),  # 5
    (8.5551, 2.6574, 1.55),
    (-5.4983, 0.8784, None),
    (10.2144, 2.7418, 1.58),
    (-5.7142, 0.1536, None),
    (-7.6317, 0.8, 1.67),  # 10
    (14.4958, 0.8389, None),
    (4.2955, 2.6841, 1.54),
    (5.2357, 0.671, None),
    (0.0, 0.3, 1.52),
    (0.0, 1.37, None),  # 15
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
lens = build(ROWS, angle=77.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
