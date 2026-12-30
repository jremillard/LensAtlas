"""US12663611B2/example-1: camera lens, 14 elements, 58.199 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 58.199 / 2.88
HALF_FIELD = 20.58

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (70.9676, 1.0, (1.816, 46.59)),  # 1
    (24.5834, 8.377, None),
    (39.1849, 3.877, (1.90366, 31.27)),
    (359.9017, 12.338, None),
    (80.4619, 1.0, (1.85026, 32.35)),  # 5
    (27.7147, 2.519, None),
    (270.1842, 2.882, (1.804, 46.6)),
    (-69.3419, 0.2, None),
    (30.8966, 6.189, (1.59319, 67.9)),
    (-36.3993, 0.2, None),  # 10
    (-50.2592, 1.0, (1.84666, 23.8)),
    (77.1654, 3.308, (1.816, 46.59)),
    (-73.3678, 1.136, None),
    (0.0, 2.0, None),  # 14: stop
    (3039.8536, 1.0, (1.90366, 31.27)),  # 15
    (26.6247, 3.179, None),
    (-37.1406, 1.0, (1.72047, 34.71)),
    (105.9932, 0.237, None),
    (69.8034, 3.653, (1.94595, 17.98)),
    (-54.1523, 24.22, None),  # 20
    (285.7257, 6.48, (1.59319, 67.9)),
    (-41.9044, 0.362, None),
    (127.284, 4.094, (1.59349, 67)),
    (-137.618, 15.048, None),
    (-42.9609, 1.0, (1.80518, 25.45)),  # 25
    (61.3138, 0.2, None),
    (36.3529, 4.66, (1.48749, 70.31)),
    (95.2752, 18.238472, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, -1.09713e-06, 2.87783e-09, -1.07908e-11, 1.5591e-14),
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
