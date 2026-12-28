"""US7177094B2/example-15: camera lens, 10 elements, 3.252 mm, f/2.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 3.252 / 2.71
HALF_FIELD = 32.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.1048, 0.7, (1.8061, 40.92)),  # 1
    (5.9446, 1.7, None),
    (0.0, 6.8, (1.8061, 40.92)),
    (0.0, 0.25, None),
    (-15.8755, 1.2, (1.7725, 49.6)),  # 5
    (-7.9342, 0.2, None),
    (-5.4811, 0.7, (1.57099, 50.8)),
    (6.5, 1.3, (1.80518, 25.42)),
    (21.9926, 9.7512, None),
    (0.0, 0.0, None),  # 10: stop
    (3.8249, 1.8, (1.7432, 49.34)),
    (8.7, 0.7, (1.84666, 23.78)),
    (3.5665, 0.5, None),
    (14.6834, 1.3, (1.72916, 54.68)),
    (-14.3114, 1.09986, None),  # 15
    (7.2299, 1.05, (1.48749, 70.23)),
    (37.5176, 2.0, None),
    (0.0, 2.6655, None),
    (-39.6012, 0.7, (1.84666, 23.78)),
    (10.0, 1.2, (1.7432, 49.34)),  # 20
    (-17.1302, 0.7, None),
    (0.0, 0.6, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -2.5409e-04, -1.8273e-05, -3.9239e-07),
    11: (0.0, -1.0303e-03, -2.5041e-05, -5.4268e-06),
    21: (0.0, 7.1492e-04, 3.4398e-04, -3.5902e-05),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
