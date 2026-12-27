"""US10678020B2/example-4: miniature camera lens, 6 elements, 4.96 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.96 / 2.3
HALF_FIELD = 18.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.5026, 0.8904, (1.544, 55.86)),  # 1
    (-5.9651, 0.04, None),
    (13.1676, 0.207, (1.661, 20.37)),  # 3: stop
    (2.4683, 0.2851, None),
    (13.726, 0.2871, (1.535, 55.66)),  # 5
    (7.8046, 0.6531, None),
    (-2.8775, 0.2, (1.544, 55.86)),
    (-180.0, 0.3454, None),
    (13.7361, 0.3461, (1.661, 20.37)),
    (-8.9841, 0.2541, None),  # 10
    (-6.9943, 0.27, (1.535, 55.66)),
    (10.472, 0.3, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.4224, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.243291, 3.345436e-02, 5.136438e-03, -1.703369e-02, 2.449009e-02, -2.138486e-02, 8.283905e-03, -9.368945e-04),
    2: (-0.3981458, 4.51947e-03, 1.783724e-01, -4.465511e-01, 6.080996e-01, -4.932983e-01, 2.247687e-01, -4.398784e-02),
    3: (0.0, 2.031833e-02, 2.461385e-01, -4.871715e-01, 4.931178e-01, -2.17169e-01, -7.276611e-03, 2.936294e-02),
    4: (1.893028, 8.205959e-02, 1.603189e-01, -1.239849e-01, 3.160078e-02, 1.811286e-01, -2.992564e-01, 2.716118e-01),
    5: (0.0, 9.591659e-02, 4.55777e-02, 1.255128e-02, -1.049472e-01, 9.766178e-02, 0.0, 0.0),
    6: (0.0, -3.369562e-02, 3.448572e-03, -1.036999e-01, 9.011875e-03, -3.48856e-02, 0.0, 0.0),
    7: (9.437693, -4.696156e-01, 5.09743e-01, -1.886331e-01, -1.342362e-01, -2.091269e-01, 0.0, 0.0),
    8: (98.99756, -4.755401e-01, 6.197621e-01, -1.257407e-01, -1.654253e-01, 5.867473e-02, 0.0, 0.0),
    9: (0.0, -1.331935e-01, -3.399897e-01, 8.014409e-01, -9.40533e-01, 6.207794e-01, -1.689167e-01, 0.0),
    10: (46.29869, -5.744238e-02, -3.004777e-01, 4.83985e-01, -3.990654e-01, 1.894554e-01, -3.687053e-02, 0.0),
    11: (8.042867, -3.112047e-01, 2.051553e-01, 3.179146e-02, -6.246174e-02, 1.441722e-02, 0.0, 0.0),
    12: (45.66465, -3.412887e-01, 2.819516e-01, -1.306701e-01, 3.287107e-02, -4.486801e-03, 0.0, 0.0),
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
