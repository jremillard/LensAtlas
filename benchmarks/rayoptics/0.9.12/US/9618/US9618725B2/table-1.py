"""Miniature camera lens, 6 elements, 4.3485 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.28882

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.45949, 0.0063274, 0.015264, -0.010395, 0.0002478, 0.0039159, -0.00085773, -0.0010615),
    2: (829.96, 0.020861, -0.0019514, 0.0030793, -0.016506, -0.0013018, 0.014527, -0.0064448),
    4: (48.129, -0.0053876, 0.014793, 0.020116, -0.044671, 0.00094496, 0.04138, -0.017384),
    5: (-2.4275, -0.0038433, 0.012807, 0.020226, -0.02575, -0.033017, 0.0065901, 0.049819),
    6: (18.254, 0.0094925, -0.061772, -0.0070539, 0.034078, -0.0020604, -0.059864, 0.09107),
    7: (21.906, 0.0034449, -0.029223, -0.0036054, 0.021176, 0.014481, 0.0051382, 0.00038887),
    8: (0.0, -0.086559, 0.0066158, 0.0078537, 0.0022689, 0.0023996, 0.0012299, -0.0011378),
    9: (0.0, -0.077481, -0.015909, 0.0015058, 0.00020327, -0.0015218, -0.00040187, 0.0011465),
    10: (4.3819, -0.025528, -0.021805, 0.010223, -0.0077055, -0.0016482, 0.00054047, 0.0005245),
    11: (-3.7272, -0.061103, 0.028581, -0.0014717, 0.0007144, -0.00036981, -7.4073e-05, 2.4421e-05),
    12: (0.0, -0.015656, 0.0083944, 4.139e-05, -9.3446e-05, -4.608e-06, 5.3866e-07, 8.1617e-08),
    13: (-21.982, -0.042812, 0.00904, -0.0016867, 0.00011351, 2.7072e-06, -2.7941e-08, -4.6246e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.69168, 0.76, 1.5441),  # 1
    (-42.35455, 0.03, None),
    (0.0, 0.015, None),
    (12.48638, 0.225, 1.651),
    (2.95447, 0.42, None),  # 5
    (-4.63794, 0.225, 1.651),
    (-5.50066, 0.05, None),
    (16.79889, 0.455, 1.5441),
    (86.7916, 0.41, None),
    (-4.2855, 0.51, 1.5441),  # 10
    (-1.25183, 0.475, None),
    (-2.92443, 0.33, 1.5441),
    (2.33347, 0.5, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.44, None),  # 15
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
lens = build(ROWS, angle=37.85)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
