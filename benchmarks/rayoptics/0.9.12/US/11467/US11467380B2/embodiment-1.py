"""Wide-angle lens, 5 elements, 1.442 mm, f/2.22. RayOptics 0.9.12.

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
EPD = 0.64955

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (1.3945, 1.0916, -2.8938, 7.5213, -16.013, 25.333, -28.015, 20.131, -8.3489, 1.5034),
    3: (7.4211, 1.268, 3.0816, -89.854, 901.47, -5190.5, 18348.0, -39236.0, 46559.0, -23616.0),
    5: (-3.3839, 0.71046, -41.51, 1309.6, -23342.0, 250090.0, -1650500.0, 6565300.0, -14427000.0, 13432000.0),
    6: (-0.94794, 0.59028, -41.386, 715.72, -7501.3, 51278.0, -229480.0, 644130.0, -1023300.0, 698730.0),
    7: (7.778, 0.27897, -39.977, 587.66, -5311.1, 31492.0, -122570.0, 299860.0, -415900.0, 248130.0),
    8: (-1.2529, 0.65565, -20.345, 198.05, -1173.5, 4458.7, -10813.0, 16132.0, -13461.0, 4798.8),
    9: (3.0805, 0.8709, -3.1801, -2.3892, 69.772, -294.57, 649.55, -833.99, 597.19, -189.02),
    10: (-2.2649, 0.65716, -5.3758, 22.32, -77.03, 210.35, -381.98, 416.04, -244.99, 60.135),
    11: (-9.7978, -0.005269, -5.3854, 22.353, -62.261, 128.18, -177.99, 150.33, -68.565, 12.88),
    12: (-2.3312, -1.0185, 1.4572, -1.5148, 1.1124, -0.4303, -0.098435, 0.19349, -0.080562, 0.011665),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.827, None),  # 1
    (-2.614, 0.28, 1.545),
    (2.226, 0.547, None),
    (0.0, -0.004, None),  # 4: stop
    (1.387, 0.696, 1.545),  # 5
    (-1.161, 0.054, None),
    (2.276, 0.211, 1.661),
    (1.303, 0.201, None),
    (-3.502, 0.573, 1.545),
    (-0.807, 0.046, None),  # 10
    (1.592, 0.355, 1.661),
    (0.706, 0.407, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.346, None),  # 14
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
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
lens = build(ROWS, angle=59.7)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
