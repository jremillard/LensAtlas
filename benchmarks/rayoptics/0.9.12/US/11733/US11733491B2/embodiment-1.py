"""Wide-angle lens, 6 elements, 2.664 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 1.11

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-86.646, 0.017517, -0.20771, 1.8366, -14.163, 72.756, -236.41, 476.6, -540.44, 264.31),
    3: (-89.901, -0.037871, -0.40438, 10.821, -141.02, 1119.2, -5431.3, 15877.0, -25615.0, 17622.0),
    5: (99.0, -0.20522, 0.032317, -3.4991, 49.393, -419.72, 2182.9, -6708.7, 11241.0, -7804.4),
    6: (-0.023235, 0.19331, -2.8578, 16.058, -76.289, 277.06, -706.58, 1170.1, -1128.1, 487.56),
    7: (-99.0, 0.11127, -1.5481, 6.4294, -23.761, 70.424, -145.44, 189.1, -137.68, 42.796),
    8: (-32.367, 0.092513, 0.0030914, -1.4108, 4.0798, -4.8573, 0.27501, 5.7725, -5.8326, 1.8461),
    9: (-54.258, -0.32413, 0.6681, -2.7383, 9.37, -22.255, 32.638, -27.006, 11.387, -1.8713),
    10: (-15.086, -0.24259, 0.27776, -0.46468, 0.28256, 0.71754, -2.1244, 2.3389, -1.1942, 0.23578),
    11: (-5.5683, -0.041714, -0.1943, 1.3663, -4.5689, 8.744, -9.8262, 6.4501, -2.2968, 0.34274),
    12: (-3.6039, -0.48462, 1.1311, -2.8685, 5.5823, -7.5805, 6.7243, -3.5895, 1.0332, -0.12269),
    13: (-0.57038, -0.14693, 0.065172, -0.089837, 0.0912, -0.054547, 0.019563, -0.0041733, 0.0004883, -2.4085e-05),
    14: (-4.9713, 0.012386, -0.066389, 0.051664, -0.022675, 0.0062213, -0.001087, 0.00011749, -7.1701e-06, 1.8917e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.264, None),  # 1
    (5.025, 0.204, 1.6701),
    (6.034, 0.06, None),
    (0.0, 0.05, None),  # 4: stop
    (26.766, 0.453, 1.5661),  # 5
    (-1.415, 0.03, None),
    (59.552, 0.2, 1.6701),
    (2.214, 0.185, None),
    (3.631, 0.349, 1.5444),
    (3.481, 0.438, None),  # 10
    (-1.653, 0.625, 1.5346),
    (-0.682, 0.03, None),
    (1.672, 0.515, 1.6701),
    (0.721, 0.52, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.641, None),  # 16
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
lens = build(ROWS, angle=50.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
