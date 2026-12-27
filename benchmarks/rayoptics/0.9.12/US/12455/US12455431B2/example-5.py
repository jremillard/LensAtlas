"""US12455431B2/example-5: wide-angle lens, 8 elements, 7.557 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 7.557 / 2.88
HALF_FIELD = 46.247

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.472, 0.4, (1.497, 81.6)),  # 1
    (3.164, 3.39, None),
    (-5.114, 0.35, (1.59551, 39.2)),
    (7.737, 1.53, (1.883, 40.8)),
    (-7.814, 0.96, None),  # 5
    (0.0, 1.02, None),  # 6: stop
    (7.875, 2.63, (1.59201, 67)),
    (-18.641, 0.42, None),
    (-30.537, 0.35, (1.75211, 25)),
    (8.499, 1.27, (1.85135, 40.1)),  # 10
    (-24.696, 1.7, None),
    (-52.424, 0.4, (1.86966, 20)),
    (24.787, 2.79, None),
    (35.85, 2.17, (1.6356, 23.9)),
    (-40.892, 0.5, None),  # 15
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.71, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -2.08566e-04, 3.53007e-06, -2.76678e-07, 0.0),
    8: (0.0, -2.16111e-03, 7.84238e-05, -8.06643e-07, 0.0),
    11: (0.0, 2.63801e-03, -1.9292e-05, 0.0, 0.0),
    14: (0.0, 6.847e-04, -1.65324e-05, 1.74589e-07, 0.0),
    15: (0.0, 5.07011e-04, -6.54251e-06, -1.5052e-07, 3.0517e-09),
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
