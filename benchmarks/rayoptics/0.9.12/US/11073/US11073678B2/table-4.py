"""Wide-angle lens, 4 elements, 2.1 mm. RayOptics 0.9.12.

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
EPD = 0.520832

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-23.4691, 0.045057, -0.019197, 0.0052167, -0.00076811, 4.5151e-05, 0.0, 0.0),
    2: (-35.6117, 0.029072, -0.018661, 0.0076918, -0.0017195, 0.00016378, -2.7175e-06, 0.0),
    4: (18.9378, -0.18549, 1.2514, -10.383, 44.081, -99.693, 94.465, 0.0),
    5: (0.0, 0.012772, -0.16261, 0.8572, -2.6898, 4.9218, -5.3981, 2.4876),
    6: (0.0, 0.26602, -0.32667, 0.31388, 0.23039, -0.47667, 0.27607, -0.055757),
    7: (-2.44, -0.057041, -0.45869, 0.99413, -1.1344, 0.69413, -0.16139, 0.0),
    8: (-1.4876, -0.31758, 0.10736, 0.006433, -0.031927, 0.01375, -0.0018118, 0.0),
    9: (-4.092, -0.13644, 0.053006, -0.015589, 0.0022763, -0.00013653, 2.7792e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6.1168, 0.5392, 1.64),  # 1
    (-3.6808, 0.63, None),
    (0.0, 0.1278, None),
    (-5.9166, 0.6098, 1.55),
    (-1.5198, 0.4547, None),  # 5
    (-1.2117, 0.723, 1.55),
    (-0.6638, 0.05, None),
    (1.3636, 0.4249, 1.67),
    (0.6216, 0.4301, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.6026, None),  # 11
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
lens = build(ROWS, angle=49.32)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
