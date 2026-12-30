"""Wide-angle lens, 6 elements, 2.172 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.987273

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-17.384, 0.11211, -0.061224, 0.027896, -0.0093201, 0.002193, -0.00034365, 3.3308e-05, -1.7239e-06, 3.2855e-08),
    3: (-30.007, 0.36588, -0.37315, 0.51595, -0.64789, 0.61541, -0.40178, 0.1676, -0.039809, 0.0040524),
    4: (-1.0321, 0.076684, -0.30387, 0.89341, -2.4062, 4.3579, -5.0678, 3.6147, -1.4296, 0.23916),
    5: (-0.97977, 0.076437, -0.40001, 2.2296, -9.6452, 28.579, -55.491, 66.739, -44.704, 12.666),
    7: (0.0, 0.0040267, 0.023589, -1.344, 12.915, -72.451, 240.31, -472.51, 507.97, -231.69),
    8: (6.9074, -0.19389, 0.18309, -1.2247, 5.8967, -17.442, 31.223, -33.985, 20.854, -5.601),
    9: (0.0, -0.34159, 0.59229, -3.5037, 13.527, -32.175, 47.872, -43.772, 22.288, -4.7658),
    10: (0.0, -0.11537, 0.12484, -0.52545, 1.3815, -1.9576, 1.6425, -0.82454, 0.22288, -0.026869),
    11: (0.0, 0.10298, -0.059899, -0.15879, 0.46328, -0.57822, 0.41804, -0.18328, 0.045734, -0.0050503),
    12: (-5.8792, -0.12384, 0.28717, -0.3999, 0.41407, -0.27716, 0.11402, -0.028043, 0.0037939, -0.0002176),
    13: (-8.7515, -0.054236, -0.011523, 0.019686, -0.0077541, 0.001562, -0.0001779, 1.1162e-05, -3.2874e-07, 2.4273e-09),
    14: (-4.1811, -0.070868, 0.027135, -0.0085938, 0.0021185, -0.00037201, 4.223e-05, -2.8436e-06, 9.5675e-08, -8.9065e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.937, None),  # 1
    (-2.177, 0.619, 1.5444),
    (-23.786, 0.595, None),
    (1.986, 0.397, 1.67),
    (2.524, 0.326, None),  # 5
    (0.0, 0.001, None),  # 6: stop
    (3.301, 0.826, 1.5444),
    (-2.904, 0.154, None),
    (175000.0, 0.35, 1.67),
    (7.159, 0.165, None),  # 10
    (-11.342, 0.864, 1.5444),
    (-1.013, 0.06, None),
    (1.523, 0.361, 1.5661),
    (0.711, 0.973, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.4, None),  # 16
]


def build(table, epd=EPD, angle=0.0, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
lens = build(ROWS, angle=57.61)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
