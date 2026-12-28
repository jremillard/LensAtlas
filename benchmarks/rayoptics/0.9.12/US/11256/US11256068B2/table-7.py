"""US11256068B2/table-7: miniature camera lens, 7 elements, 6.79 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 6.79 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 41.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.723, 1.1, (1.544, 56.1)),  # 1: stop
    (12.203, 0.181, None),
    (8.384, 0.23, (1.671, 19.3)),
    (4.498, 0.529, None),
    (83.525, 0.424, (1.544, 56.1)),  # 5
    (-31.911, 0.232, None),
    (-40.873, 0.408, (1.661, 20.4)),
    (497.247, 0.678, None),
    (6.912, 0.373, (1.568, 37.4)),
    (5.807, 0.443, None),  # 10
    (2.544, 0.541, (1.544, 56.1)),
    (6.584, 1.354, None),
    (-4.071, 0.42, (1.544, 56.1)),
    (7.701, 0.377, None),
    (0.0, 0.21, (1.514, 64.2)),  # 15
    (0.0, 0.33, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0394, 4e-03, 6.9e-03, -8.4e-03, 6.9e-03, -3.6e-03, 1.2e-03, -3e-04, 3.23e-05, -1.74e-06),
    2: (21.6009, -1.71e-02, 4.6e-03, 8.2e-03, -1.27e-02, 8.9e-03, -3.7e-03, 9e-04, -1e-04, 7.09e-06),
    3: (15.9987, -5.25e-02, 3.25e-02, 3.7e-03, -2.32e-02, 2.11e-02, -1.03e-02, 3e-03, -5e-04, 3.06e-05),
    4: (1.0581, -4.12e-02, 3.4e-02, -1.11e-02, 3.9e-03, -5.7e-03, 5.9e-03, -2.9e-03, 7e-04, -1e-04),
    5: (0.0, -2.1e-02, -1.8e-02, 4.75e-02, -7.05e-02, 6.51e-02, -3.74e-02, 1.29e-02, -2.5e-03, 2e-04),
    6: (-76.4723, -3.73e-02, 2.35e-02, -5.03e-02, 6.66e-02, -5.27e-02, 2.6e-02, -7.9e-03, 1.3e-03, -1e-04),
    7: (0.0, -4.1e-02, 6.4e-03, -8.1e-03, 6.8e-03, -2.2e-03, -3e-04, 4e-04, -1e-04, 1.26e-05),
    8: (0.0, -3.54e-02, 1.3e-02, -1.45e-02, 1.06e-02, -4.5e-03, 1.1e-03, -1e-04, -7.15e-06, 1.59e-06),
    9: (0.0, -6.25e-02, 3.99e-02, -2.18e-02, 8.1e-03, -2.2e-03, 4e-04, -1e-04, 0.0, -1.37e-07),
    10: (-99.0, -6.03e-02, 2.41e-02, -7.6e-03, 1.6e-03, -2e-04, 2.98e-05, -3.23e-06, 2.1e-07, -5.68e-09),
    11: (-7.2394, 1.02e-02, -1.02e-02, 2.1e-03, -4e-04, 1e-04, -5.72e-06, 3.13e-07, -9.05e-09, 1.08e-10),
    12: (-27.2182, 3.62e-02, -1.82e-02, 3.9e-03, -6e-04, 1e-04, -4.38e-06, 2.05e-07, -5.44e-09, 6.16e-11),
    13: (-4.2405, -3.38e-02, 6.5e-03, -4e-04, 1.56e-06, 1.38e-06, -8.01e-08, 1.82e-09, -1.07e-11, -1.27e-13),
    14: (-54.8281, -2.18e-02, 3.2e-03, -3e-04, 1.25e-05, -3.05e-07, 1.15e-08, -8.25e-10, 2.96e-11, -3.74e-13),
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
# From surface 14, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
