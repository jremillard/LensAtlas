"""Phone camera lens with four elements, 1.86 mm F/2.4, primary imager. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.1  # nm
STOP = 2
EPD = 0.77006
DISTANCE = 500.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.0, -0.2991295, -0.42082126, -3.6053673, 0.0, 0.0, 0.0),
    4: (-1.0, -0.41392061, 0.2210383, -0.95601401, 0.0, 0.0, 0.0),
    5: (-1.0, 0.66300841, 0.80122276, -0.22383053, 0.0, 0.0, 0.0),
    6: (-1.0, 0.27749396, -0.14332913, 0.6634148, 0.0, 0.0, 0.0),
    7: (-1.0, 0.36093422, -1.9277157, 2.8468809, -2.4050601, 0.60484699, 0.0),
    8: (-1.0, 0.054752217, -0.72010582, 0.85243312, -0.54478282, 0.15635114, 0.0),
    9: (-1.0, -1.1857992, 1.0065905, -0.70869252, 0.38778321, -0.10586822, 0.0084956013),
    10: (-1.0, -0.79559643, 0.55726202, -0.25233833, 0.058308261, -0.0058827675, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (0.0, 0.015, None),
    (1.78771851, 0.7, 1.547239),
    (-0.798945469, 0.2193477, None),
    (-0.456155684, 0.379, 1.644357),  # 5
    (-1.062717371, 0.06708561, None),
    (2.212648926, 0.353, 1.644357),
    (1.662528854, 0.06708557, None),
    (0.717204676, 0.436, 1.537302),
    (0.842116368, 0.2082446, None),  # 10
    (0.0, 0.3, 1.518723),
    (0.0, 0.15, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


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
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
lens = build(ROWS, angle=40.05)
out["ih"] = chief_ray_height(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
