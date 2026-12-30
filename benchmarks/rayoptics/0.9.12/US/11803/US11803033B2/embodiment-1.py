"""Wide-angle lens, 5 elements, 2.135 mm, f/2.25. RayOptics 0.9.12.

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
EPD = 0.948889

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (15.679, 0.33535, -0.35255, 0.42214, -0.33824, 0.064943, 0.16835, -0.17693, 0.071664, -0.010886),
    3: (-62.628, 0.33991, 0.94364, -8.042, 32.372, -79.036, 120.92, -112.47, 57.58, -12.374),
    5: (-9.4953, 0.26528, -6.8222, 98.712, -877.13, 4864.4, -16942.0, 35847.0, -41992.0, 20852.0),
    6: (15.231, -0.087533, -2.8214, 27.033, -148.75, 501.65, -1069.6, 1404.2, -1036.9, 329.33),
    7: (-60.16, 0.049281, -1.8583, 5.2057, -7.4473, 3.6254, -0.58858, 6.437, -9.7696, 4.0536),
    8: (-21.524, 0.30462, -2.305, 6.7327, -11.948, 13.953, -11.075, 5.9194, -1.9318, 0.28498),
    9: (11.382, 0.38403, -1.1277, 1.7069, -0.78527, -1.0747, 1.7822, -1.0728, 0.29916, -0.032105),
    10: (-1.9436, -0.012917, -0.11493, 0.0086616, 0.51052, -1.097, 1.1101, -0.59324, 0.16028, -0.017178),
    11: (-51.85, 0.03278, -0.66413, 1.3357, -1.5885, 1.1985, -0.57937, 0.17301, -0.028809, 0.0020311),
    12: (-3.3147, -0.2474, 0.22304, -0.14496, 0.064757, -0.019743, 0.0040088, -0.00051672, 3.8113e-05, -1.2198e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.923, None),  # 1
    (-6.27, 0.327, 1.5444),
    (10.435, 0.596, None),
    (0.0, 0.013, None),  # 4: stop
    (3.197, 0.651, 1.5444),  # 5
    (-4.346, 0.174, None),
    (2.65, 0.231, 1.661),
    (2.459, 0.133, None),
    (-7.36, 1.08, 1.5444),
    (-0.947, 0.097, None),  # 10
    (2.873, 0.717, 1.6701),
    (0.929, 0.488, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.396, None),  # 14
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
lens = build(ROWS, angle=59.7)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
