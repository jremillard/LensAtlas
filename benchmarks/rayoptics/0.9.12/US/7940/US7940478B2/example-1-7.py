"""US7940478B2/example-1-7: camera lens, 5 elements, 14.26 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 14.26 / 2.83
HALF_FIELD = 31.035

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.0147, 0.9, (1.6779, 54.89)),  # 1
    (5.4694, 0.9, None),
    (7.6437, 1.75, (1.883, 40.76)),
    (30.8895, 0.25, None),
    (0.0, 1.6, None),  # 5
    (0.0, 2.0676, None),  # 6: stop
    (0.0, 1.25, None),
    (-5.1623, 0.95, (1.8081, 22.76)),
    (-14.4718, 2.75, (1.755, 52.32)),
    (-6.7218, 0.2, None),  # 10
    (26.5149, 2.85, (1.59201, 67.02)),
    (-18.8905, 10.5324, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 1.5, None),
    (0.0, 1.87, (1.51633, 64.14)),  # 15
    (0.0, 0.4, None),
    (0.0, 0.7, (1.51633, 64.14)),
    (0.0, 0.544916, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.4173, -6.4702e-04, -2.1283e-05, -4.5161e-07, -6.2922e-08),
    12: (4.585, 2.2637e-04, 8.5167e-07, 1.1963e-08, 1.529e-10),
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
