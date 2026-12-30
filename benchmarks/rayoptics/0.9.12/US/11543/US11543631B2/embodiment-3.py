"""Wide-angle lens, 5 elements, 1.925 mm, f/2.05. RayOptics 0.9.12.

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
EPD = 0.939024

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-30.928, 0.33366, 0.15886, -2.9833, 17.657, -57.544, 113.66, -134.78, 88.203, -24.656),
    3: (-27.169, 0.83854, -5.2058, 78.654, -752.47, 4614.5, -17891.0, 42437.0, -56218.0, 31787.0),
    5: (65.175, 0.067478, -0.88803, 20.752, -536.56, 7680.7, -63927.0, 306060.0, -784060.0, 832600.0),
    6: (7.2805, -1.0773, 3.215, -9.0955, -10.964, 150.16, -633.59, 1802.1, -3042.5, 2129.4),
    7: (99.0, -1.7728, 8.5483, -76.91, 557.93, -2719.4, 8180.1, -14402.0, 13499.0, -5130.7),
    8: (2.0326, -0.74097, 1.3197, 0.15459, -8.7191, 27.359, -58.431, 84.883, -69.06, 23.024),
    9: (-1.0927, 0.20263, -1.618, 9.4483, -29.039, 53.066, -61.535, 42.698, -14.433, 1.0926),
    10: (-0.93892, -0.22111, 2.95, -13.401, 36.51, -64.278, 73.831, -53.114, 21.565, -3.7421),
    11: (-34.14, 0.27253, -1.0934, 2.0608, -2.7763, 2.6121, -1.6367, 0.63351, -0.13404, 0.011672),
    12: (-4.2871, -0.11962, 0.087831, -0.10361, 0.095673, -0.056839, 0.020831, -0.0045612, 0.00054606, -2.7353e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.569, None),  # 1
    (3.408, 0.326, 1.6359),
    (3.047, 0.243, None),
    (0.0, -0.013, None),  # 4: stop
    (4.825, 0.581, 1.545),  # 5
    (-3.3, 0.082, None),
    (2177.491, 0.304, 1.661),
    (3.575, 0.1, None),
    (-4.575, 0.896, 1.545),
    (-0.764, 0.04, None),  # 10
    (1.429, 0.563, 1.6153),
    (0.694, 0.49, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.411, None),  # 14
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
lens = build(ROWS, angle=48.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
