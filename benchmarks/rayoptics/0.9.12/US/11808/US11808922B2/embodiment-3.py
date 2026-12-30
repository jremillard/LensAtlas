"""Wide-angle lens, 6 elements, 2.259 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.02682

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (181.98, 0.40719, -0.51865, 0.60181, -0.52709, 0.27175, -0.074236, 0.0087993),
    3: (-0.42936, 0.65614, -0.30491, -0.070741, 2.3917, -3.7155, 0.66838, 1.1076),
    5: (-16.303, 0.15329, -0.07672, -0.98661, 5.3932, -18.411, 32.53, -25.225),
    6: (-2.0692, -0.18104, -0.59907, 2.2132, -4.99, 6.0944, -3.6849, 0.58984),
    7: (-200.0, 0.01014, -1.1479, 1.9142, -1.2147, -1.0447, 1.8431, -0.62761),
    8: (-200.0, 0.18223, -0.69481, 0.7837, -0.067007, -0.72315, 0.64939, -0.16504),
    9: (-15.454, -0.33288, 0.90483, -1.5398, 1.7332, -1.2137, 0.47893, -0.082451),
    10: (-58.62, -0.14117, -0.3988, 1.0185, -1.2655, 0.92594, -0.35191, 0.052404),
    11: (3.2032, 0.25018, -0.42154, 0.40239, -0.28572, 0.1168, -0.02385, 0.0019053),
    12: (-7.3428, 0.27669, 0.011845, -0.22346, 0.16585, -0.058907, 0.010548, -0.0007538),
    13: (-4.573, -0.14157, 0.017768, -0.045427, 0.056833, -0.030897, 0.0078086, -0.00074372),
    14: (-4.1269, -0.097153, 0.015073, 0.0069643, -0.0052965, 0.0014057, -0.00017457, 8.5305e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.836, None),  # 1
    (78.432, 0.279, 1.5444),
    (1.808, 0.557, None),
    (0.0, -0.077, None),  # 4: stop
    (2.505, 0.868, 1.5444),  # 5
    (-2.139, 0.171, None),
    (-10471.576, 0.21, 1.661),
    (5.239, 0.104, None),
    (2.921, 0.477, 1.5444),
    (2.874, 0.28, None),  # 10
    (4.594, 0.615, 1.5444),
    (-1.183, 0.112, None),
    (1.538, 0.402, 1.661),
    (0.689, 0.636, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.456, None),  # 16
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
lens = build(ROWS, angle=58.45)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
