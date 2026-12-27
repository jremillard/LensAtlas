"""US10481370B2/example-1: camera lens, 7 elements, 1 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 2.87
HALF_FIELD = 38.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.9738, 0.0649, (1.51823, 58.82)),  # 1
    (0.4819, 0.2865, None),
    (0.7445, 0.1189, (1.72916, 54.61)),
    (1.6219, 0.0676, None),
    (1.0084, 0.1568, (1.816, 46.59)),  # 5
    (-0.7623, 0.0757, (1.60342, 38.03)),
    (8.5872, 0.0703, None),
    (0.0, 0.127, None),  # 8: stop
    (-0.6482, 0.0432, (1.80809, 22.74)),
    (-11.281, 0.0108, None),  # 10
    (-3.7444, 0.1135, (1.816, 46.59)),
    (-0.7338, 0.0054, None),
    (-1.6423, 0.0757, (1.80139, 45.46)),
    (-1.0658, 0.8, None),
    (0.0, 0.0508, (1.5168, 64.2)),  # 15
    (0.0, 0.0703, None),
    (0.0, 0.0378, (1.5168, 64.2)),
    (0.0, 0.0763, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 7.29513e-01, 3.24822e+00, 0.0, 3.1024e+01),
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
