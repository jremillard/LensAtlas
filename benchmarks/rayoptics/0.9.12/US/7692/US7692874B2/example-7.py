"""US7692874B2/example-7: miniature camera lens, 3 elements, 3.48 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.48 / 2.8
HALF_FIELD = 38.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.24, None),  # 1: stop
    (2.323, 0.94, (1.52559, 56.45)),
    (-1.684, 0.25, None),
    (-0.771, 0.48, (1.58393, 30.21)),
    (-1.418, 0.71, None),  # 5
    (1.647, 0.65, (1.52559, 56.45)),
    (1.42, 0.5, None),
    (0.0, 0.5, (1.51633, 64.14)),
    (0.0, 0.54, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.373, -6.48922e-02, -7.14622e-02, -3.64287e-02, 6.17409e-02),
    3: (0.0, -4.68358e-02, 2.92909e-02, 2.90073e-02, -8.75951e-03),
    4: (-1.002, 4.06561e-01, -1.21298e-02, -2.79473e-02, 3.67448e-03),
    5: (-0.959, 2.538e-01, 6.85022e-02, -5.74446e-02, 1.1539e-02),
    6: (-5.072, -2.83124e-02, -1.16295e-02, 3.75786e-03, -3.02246e-04),
    7: (-4.453, -2.25374e-02, -7.90523e-03, 2.0471e-03, -1.94628e-04),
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
# From surface 7, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[6:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
