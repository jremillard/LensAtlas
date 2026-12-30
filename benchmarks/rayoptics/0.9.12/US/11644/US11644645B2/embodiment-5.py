"""Wide-angle lens, 4 elements, 1.415 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 0.643182

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-97.028, 0.38559, -0.2614, -0.33558, 1.8712, -3.639, 4.0934, -2.751, 1.0245, -0.16238),
    3: (19.847, 0.64182, 0.41625, -5.5612, 3.1555, 129.69, -640.68, 1393.0, -1474.4, 611.79),
    5: (99.0, -0.49423, 4.2453, -145.41, 2113.0, -17478.0, 80870.0, -202360.0, 242890.0, -88350.0),
    6: (-144.99, -1.0999, -2.5699, 50.012, -447.23, 2382.5, -7970.8, 16291.0, -18555.0, 8993.7),
    7: (-6.1684, -0.17737, -0.23599, 2.7783, -12.871, 30.071, -39.626, 28.9, -9.6428, 0.66919),
    8: (-1.6921, 0.92315, -3.8864, 14.357, -40.282, 76.47, -96.482, 78.349, -37.205, 7.8455),
    9: (-5.9044, -0.37717, -1.5211, 6.1613, -14.573, 19.88, -14.157, 4.3362, -0.12735, -0.092003),
    10: (-3.3673, -0.54589, 0.54574, -0.43853, 0.20077, 0.048208, -0.11707, 0.060845, -0.013921, 0.0012114),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.95, None),  # 1
    (-8.078, 0.434, 1.5444),
    (4.039, 0.516, None),
    (0.0, 0.086, None),  # 4: stop
    (-11.829, 0.568, 1.5444),  # 5
    (-23.657, 0.085, None),
    (1.244, 0.878, 1.5444),
    (-0.816, 0.03, None),
    (1.059, 0.266, 1.67),
    (0.522, 0.381, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.573, None),  # 12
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
lens = build(ROWS, angle=57.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
