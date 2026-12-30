"""Wide-angle lens, 6 elements, 2.092 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 0.871667

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, 0.23873, -0.19843, 0.13936, -0.072248, 0.02588, -0.0061907, 0.00094071, -8.2164e-05, 3.1469e-06),
    3: (0.0, 0.28254, -0.15341, -0.067151, 0.30814, -0.37886, 0.23426, -0.079117, 0.014013, -0.0010242),
    4: (0.0, -0.1018, 0.060694, -1.4758, 6.6146, -18.438, 33.584, -37.21, 22.644, -5.8158),
    5: (0.0, -0.023281, -0.40653, 2.3477, -11.534, 47.699, -137.73, 266.17, -304.94, 154.27),
    7: (0.0, -0.021746, -0.46411, 7.8462, -82.122, 514.51, -1982.8, 4560.5, -5705.8, 2973.8),
    8: (0.0, -0.23374, 0.076464, -0.87064, 2.5636, -2.6205, -11.104, 43.83, -62.085, 32.836),
    9: (0.0, -0.45426, 0.6507, -3.985, 15.812, -41.862, 70.238, -70.295, 37.467, -7.836),
    10: (0.0, -0.31416, 0.40443, -0.90417, 1.9756, -2.9454, 2.7966, -1.6085, 0.51128, -0.069002),
    11: (0.0, -0.098681, 0.096239, -0.18484, 0.58451, -0.97347, 0.85217, -0.41335, 0.10759, -0.011954),
    12: (-1.0, 0.22999, -0.29792, 0.27107, -0.14663, 0.0079249, 0.060899, -0.047005, 0.014696, -0.0016862),
    13: (-21.075, -0.046261, -0.03598, 0.046489, -0.022943, 0.0063008, -0.0010324, 9.943e-05, -5.0967e-06, 1.0283e-07),
    14: (-4.1343, -0.070897, 0.024382, -0.0045854, 0.00027232, 5.3448e-05, -1.2687e-05, 1.1326e-06, -4.8038e-08, 7.8349e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.723, None),  # 1
    (-19.227, 0.28, 1.5352),
    (3.245, 0.944, None),
    (2.456, 0.328, 1.5981),
    (5.264, 0.171, None),  # 5
    (0.0, 0.05, None),  # 6: stop
    (10.34, 0.547, 1.5352),
    (-2.368, 0.273, None),
    (39.245, 0.28, 1.6713),
    (4.303, 0.128, None),  # 10
    (-15.696, 1.165, 1.5352),
    (-0.857, 0.297, None),
    (1.83, 0.353, 1.6287),
    (0.707, 0.534, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.44, None),  # 16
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
lens = build(ROWS, angle=58.025)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
