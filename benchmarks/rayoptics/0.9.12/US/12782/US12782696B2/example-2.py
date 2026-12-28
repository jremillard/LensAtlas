"""US12782696B2/example-2: camera lens, 8 elements, 75.907 mm, f/1.48. RayOptics 0.9.12.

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
EPD = 75.907 / 1.48
HALF_FIELD = 16.098

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (67.917, 8.4, (1.90109, 42.85)),  # 1
    (605.0464, 0.626, None),
    (57.7434, 5.238, (1.75002, 58.39)),
    (123.4468, 6.739, None),
    (-911.579, 1.8, (1.84666, 23.78)),  # 5
    (41.5245, 9.001, None),
    (0.0, 2.508, None),  # 7: stop
    (57.6803, 5.163, (1.8042, 46.5)),
    (8704.3538, 3.684, None),
    (-941.887, 1.297, (1.48749, 70.44)),  # 10
    (35.8899, 20.137, None),
    (0.0, 4.57, None),
    (66.3026, 14.412, (1.9968, 42.77)),
    (-40.6808, 1.7, (1.5927, 35.45)),
    (-97.2186, 4.313, None),  # 15
    (-42.8945, 1.85, (1.84666, 23.78)),
    (-197.4151, 18.619, None),
    (0.0, 2.5, (1.51633, 64.15)),
    (0.0, 1.025, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 3.24697e-07, -3.57689e-09, 1.79819e-11, -2.44845e-14),
    16: (0.0, -5.10314e-07, 6.84468e-09, -1.48313e-11, 1.23711e-14),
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
