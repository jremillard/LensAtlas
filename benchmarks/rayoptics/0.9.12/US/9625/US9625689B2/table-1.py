"""US9625689B2/table-1: camera lens, 15 elements, 28.5 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 28.5 / 1.45
HALF_FIELD = 37.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (84.252, 2.4, (1.741, 52.67)),  # 1
    (30.284, 6.24, None),
    (57.477, 2.1, (1.7725, 49.6)),
    (36.791, 0.2, (1.55389, 38.09)),
    (32.506, 12.47, None),  # 5
    (498.367, 6.33, (1.744, 44.79)),
    (-54.7, 1.3, (1.52699, 53)),
    (320.562, 0.2, None),
    (84.738, 5.36, (1.74806, 50)),
    (-139.358, 5.0, None),  # 10
    (-75.418, 1.3, (1.48749, 70.4)),
    (53.719, 2.98, (1.834, 37.16)),
    (118.654, 7.55, None),
    (45.171, 3.76, (1.6968, 55.52)),
    (121.944, 0.2, None),  # 15
    (39.937, 6.09, (1.6968, 55.52)),
    (-136.788, 0.2, None),
    (138.447, 1.3, (1.62004, 36.3)),
    (27.404, 5.0, None),
    (0.0, 6.67, None),  # 20: stop
    (-22.64, 1.3, (1.78472, 25.68)),
    (65.85, 5.67, (1.7725, 49.6)),
    (-59.294, 1.14, None),
    (256.664, 6.0, (1.741, 52.67)),
    (-37.599, 0.2, None),  # 25
    (-56.322, 4.25, (1.7725, 49.61)),
    (-31.87, 38.106066, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.9571, -6.54648e-08, -1.07103e-09, -2.03329e-12),
    23: (-20.4965, 2.12065e-06, 3.80233e-08, -5.28645e-11),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
