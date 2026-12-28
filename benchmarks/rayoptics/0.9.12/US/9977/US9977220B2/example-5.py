"""US9977220B2/example-5: camera lens, 11 elements, 33.3 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 33.3 / 2.3
HALF_FIELD = 28.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 2.0, (1.51633, 64.1)),  # 1
    (0.0, 2.0, None),
    (-756.254, 2.5, (1.43875, 94.9)),
    (23.669, 5.18, None),
    (241.465, 2.5, (1.497, 81.5)),  # 5
    (30.573, 7.47, None),
    (27.483, 7.8, (1.85478, 24.8)),
    (-257.43, 8.51, None),
    (-37.126, 1.5, (1.85478, 24.8)),
    (18.43, 7.5, (1.59522, 67.7)),  # 10
    (-48.707, 0.1, None),
    (0.0, 0.1, None),  # 12: stop
    (25.327, 7.7, (1.59522, 67.7)),
    (-44.495, 7.24, None),
    (-23.719, 2.0, (1.65412, 39.7)),  # 15
    (19.603, 6.9, (1.59522, 67.7)),
    (-119.93, 0.15, None),
    (36.095, 5.7, (1.80809, 22.8)),
    (-117.895, 14.52, None),
    (-20.283, 2.5, (1.83481, 42.7)),  # 20
    (-79.446, 0.3, None),
    (39.556, 5.35, (1.883, 40.8)),
    (87.585, 7.98, None),
    (0.0, 1.0, (1.51, 63)),
    (0.0, 1.5, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    21: (0.0, 2.1357e-05, -2.67694e-08, 2.07658e-10, -1.60296e-12, 3.19219e-15),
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
