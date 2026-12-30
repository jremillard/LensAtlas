"""Wide-angle lens, 4 elements, 1.84 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 0.836364

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-29.756, 0.32859, 0.4227, -6.2732, 31.122, -86.912, 148.48, -153.2, 87.234, -20.873),
    3: (-17.701, 1.1276, -3.0322, 56.117, -698.36, 5581.9, -27353.0, 80421.0, -128170.0, 83520.0),
    5: (50.121, 0.32249, -5.4361, 141.58, -2099.1, 19311.0, -110610.0, 381470.0, -720970.0, 568060.0),
    6: (-150.25, 0.35648, -4.994, 17.077, -37.23, 54.706, -53.688, 33.821, -12.447, 2.0657),
    7: (-1.4712, 0.3251, -3.0089, 9.6885, -19.412, 25.183, -21.121, 11.042, -3.2658, 0.41654),
    8: (-4.0245, 0.46524, -1.5681, 3.5641, -6.1208, 6.983, -5.0569, 2.2337, -0.54892, 0.057572),
    9: (-3.0398, 0.051895, -1.231, 1.988, -2.4328, 2.3384, -1.507, 0.58756, -0.12391, 0.010784),
    10: (-5.4918, -0.10548, -0.222, 0.4177, -0.36324, 0.1896, -0.061794, 0.012318, -0.0013763, 6.6134e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.722, None),  # 1
    (3.001, 0.55, 1.67),
    (1.686, 0.172, None),
    (0.0, -0.014, None),  # 4: stop
    (5.705, 1.397, 1.5444),  # 5
    (5.161, 0.044, None),
    (1.263, 1.151, 1.5444),
    (-1.059, 0.071, None),
    (3.171, 0.661, 1.67),
    (0.928, 0.443, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.211, None),  # 12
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
lens = build(ROWS, angle=49.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
