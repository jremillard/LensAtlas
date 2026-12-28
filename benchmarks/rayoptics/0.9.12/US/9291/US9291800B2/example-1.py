"""US9291800B2/example-1: wide-angle lens, 7 elements, 2.9 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.9 / 1.85
HALF_FIELD = 48.98

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.506, 0.8, (1.804, 46.6)),  # 1
    (4.605, 1.06, None),
    (5.351, 0.8, (1.58313, 59.4)),
    (2.411, 5.32, None),
    (44.521, 1.72, (2.00069, 25.5)),  # 5
    (-11.719, 2.47, None),
    (0.0, 1.87, None),  # 7: stop
    (23.066, 0.8, (1.95906, 17.5)),
    (5.578, 3.43, (1.55332, 71.7)),
    (-8.933, 0.15, None),  # 10
    (20.695, 1.63, (1.497, 81.5)),
    (-30.189, 0.09, None),
    (9.814, 1.89, (1.7725, 49.6)),
    (184.683, 3.99, None),
    (0.0, 0.5, (1.51633, 64.1)),  # 15
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.04978, 1.81276e-03, -2.22766e-04, 1.40361e-05, -5.52816e-07, 1.00402e-08),
    4: (-0.951025, 5.11349e-03, -4.40018e-04, 3.54637e-05, -3.15904e-06, 1.08491e-07),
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
