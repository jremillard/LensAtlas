"""Wide-angle lens, 5 elements, 2.102 mm, f/2.25. RayOptics 0.9.12.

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
EPD = 0.934222

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (6.3793, 0.32503, -0.19541, -0.060024, 0.61925, -1.1682, 1.1917, -0.70006, 0.2189, -0.028136),
    3: (-7.9169, 0.43844, 0.36827, -3.2247, 13.579, -34.583, 56.165, -54.242, 27.519, -5.6068),
    5: (-3.1915, 0.29669, -6.736, 92.906, -796.15, 4327.5, -14942.0, 31621.0, -37284.0, 18712.0),
    6: (-8.0082, -0.098389, -2.611, 28.558, -171.23, 611.59, -1338.5, 1755.4, -1268.6, 389.77),
    7: (-56.001, -0.3395, 0.42611, -0.92226, -1.4054, 11.661, -27.195, 33.271, -21.97, 6.1791),
    8: (-16.586, -0.2085, 0.2025, 0.10407, -1.3106, 3.4432, -4.8041, 3.7803, -1.5675, 0.26404),
    9: (10.577, 0.081878, -0.2068, 0.61567, -0.64539, -0.023441, 0.60615, -0.54504, 0.21122, -0.032105),
    10: (-2.404, -0.12163, 0.29145, -0.89606, 1.7716, -2.189, 1.6843, -0.76724, 0.18718, -0.01873),
    11: (-17.602, -0.14902, 0.080359, -0.15378, 0.26611, -0.30288, 0.20097, -0.075572, 0.015016, -0.0012253),
    12: (-4.1608, -0.19058, 0.1819, -0.13595, 0.069156, -0.023654, 0.005333, -0.00075636, 6.0699e-05, -2.0815e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.951, None),  # 1
    (-9.425, 0.32, 1.5444),
    (5.61, 0.631, None),
    (0.0, 0.0, None),  # 4: stop
    (3.609, 0.556, 1.5444),  # 5
    (-2.874, 0.221, None),
    (3.437, 0.23, 1.661),
    (2.497, 0.115, None),
    (-7.864, 1.219, 1.5444),
    (-0.843, 0.089, None),  # 10
    (1.825, 0.498, 1.67),
    (0.719, 0.5, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.521, None),  # 14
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
lens = build(ROWS, angle=60.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
