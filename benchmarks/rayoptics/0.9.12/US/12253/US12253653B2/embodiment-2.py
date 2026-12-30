"""Miniature camera lens, 4 elements, 2.256 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.02545

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-6.3524, 0.51697, 0.24206, -6.328, 31.178, -86.828, 148.45, -152.78, 86.623, -20.755),
    3: (-7.8466, 3.346, -13.62, 69.08, -619.58, 5439.8, -28227.0, 80662.0, -117610.0, 67436.0),
    5: (-20.258, 0.45523, -3.1855, 107.52, -1945.4, 19289.0, -112000.0, 380780.0, -702910.0, 544190.0),
    6: (-49.92, 0.22266, -4.8556, 17.086, -37.256, 54.714, -53.668, 33.824, -12.461, 2.0612),
    7: (-7.743, 0.54243, -2.9982, 9.4267, -19.26, 25.141, -21.139, 11.05, -3.2582, 0.41628),
    8: (-9.9378, 0.854, -1.6727, 3.4969, -6.1315, 6.987, -5.0527, 2.2354, -0.54889, 0.056979),
    9: (-20.891, 0.21718, -1.113, 1.9969, -2.4915, 2.3095, -1.504, 0.58994, -0.12019, 0.010138),
    10: (-9.5803, -0.047307, -0.26527, 0.4132, -0.36344, 0.18931, -0.061961, 0.01229, -0.001339, 0.00012406),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.196, None),  # 1
    (1.003, 0.631, 1.67),
    (0.566, 0.565, None),
    (0.0, -0.041, None),  # 4: stop
    (1.671, 1.79, 1.5444),  # 5
    (1.367, 0.023, None),
    (1.083, 0.539, 1.5444),
    (-0.764, 0.026, None),
    (0.541, 0.125, 1.67),
    (0.359, 0.443, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.806, None),  # 12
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
lens = build(ROWS, angle=44.8)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
