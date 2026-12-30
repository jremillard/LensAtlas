"""Wide-angle lens, 6 elements, 2.851 mm, f/2.24. RayOptics 0.9.12.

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
EPD = 1.27277

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (3.2568, 0.13961, 0.18129, -1.1675, 3.4496, -6.0152, 6.4641, -4.1902, 1.4997, -0.22772),
    3: (3.8484, 0.37473, -1.763, 10.947, -39.036, 80.196, -84.643, 23.671, 30.87, -20.868),
    5: (-1.0247, 0.066883, -0.92806, 7.8557, -42.395, 143.33, -306.48, 401.25, -293.5, 91.6),
    6: (12.206, -0.14939, 0.081105, 0.68696, -6.6253, 24.169, -48.668, 56.495, -35.469, 9.3),
    7: (-92.87, -0.31935, -0.22803, 2.6667, -10.81, 25.153, -36.498, 32.742, -16.518, 3.5713),
    8: (-96.246, 0.019893, -1.0015, 3.5279, -7.0918, 8.9636, -7.2644, 3.6933, -1.0764, 0.13771),
    9: (242.8, -0.018993, -0.36623, 1.388, -2.3235, 2.2588, -1.3618, 0.50386, -0.10509, 0.009456),
    10: (-0.80749, -0.27112, 0.71454, -1.0699, 1.124, -0.78354, 0.34956, -0.095086, 0.014283, -0.00090607),
    11: (-0.28239, -0.17454, 0.13069, -0.08299, 0.045584, -0.021622, 0.0023322, 0.0018776, -0.00061445, 5.316e-05),
    12: (-1.5526, 0.095081, -0.36285, 0.44384, -0.312, 0.13337, -0.035405, 0.0057199, -0.00051579, 1.9921e-05),
    13: (-6.5117, -0.15585, 0.024354, -0.0085803, 0.016136, -0.0091373, 0.0024663, -0.00035906, 2.7389e-05, -8.647e-07),
    14: (-2.8944, -0.19227, 0.12182, -0.058472, 0.019885, -0.0045287, 0.00066758, -6.1068e-05, 3.1543e-06, -7.034e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.791, None),  # 1
    (4.387, 0.299, 1.5346),
    (2.186, 0.492, None),
    (0.0, 0.211, None),  # 4: stop
    (3.216, 0.638, 1.5444),  # 5
    (-3.877, 0.32, None),
    (8.768, 0.326, 1.67),
    (3.225, 0.176, None),
    (23.13, 1.173, 1.5444),
    (-1.454, 0.021, None),  # 10
    (3.836, 0.244, 1.67),
    (3.836, 0.315, None),
    (1.202, 0.329, 1.5444),
    (0.689, 0.5, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.613, None),  # 16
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
lens = build(ROWS, angle=55.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
