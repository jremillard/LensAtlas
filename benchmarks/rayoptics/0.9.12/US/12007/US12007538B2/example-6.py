"""US12007538B2/example-6: camera lens, 14 elements, 28 mm, f/1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 28 / 1.42
HALF_FIELD = 37.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (59.989, 1.8, (1.95906, 17.5)),  # 1
    (30.006, 7.4, None),
    (73.542, 9.0, (1.97859, 20.6)),
    (-290.519, 1.5, (1.47106, 83.9)),
    (24.194, 14.19, None),  # 5
    (-80.0, 1.5, (1.67128, 57.8)),
    (-266.628, 5.0, None),
    (64.626, 5.0, (1.58055, 31.5)),
    (-313.228, 5.0, None),
    (-49.719, 2.0, (1.67038, 26.9)),  # 10
    (44.135, 11.45, (1.56508, 67.1)),
    (-47.302, 5.0, None),
    (0.0, 1.5, None),  # 13: stop
    (38.787, 12.51, (1.72714, 54.8)),
    (-74.529, 0.1, None),  # 15
    (52.873, 5.98, (1.95906, 17.5)),
    (-278.535, 1.5, (1.69634, 24.6)),
    (30.0, 11.47, None),
    (-37.873, 1.5, (1.86551, 23.6)),
    (71.699, 0.1, None),  # 20
    (50.125, 6.63, (1.64778, 59.4)),
    (-27.059, 2.0, None),
    (-65.534, 4.9, (1.46434, 85.8)),
    (-26.751, 0.1, None),
    (-42.638, 1.5, (1.98653, 22.1)),  # 25
    (-169.152, 19.93, None),
    (0.0, 1.6, (1.51633, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -1.51782e-06, -2.48754e-09, -2.86357e-12, 2.08832e-15),
    18: (0.0, 6.93613e-06, 1.36289e-08, 3.73232e-11, 0.0),
    21: (0.0, -6.5883e-06, 1.57407e-08, 0.0, 0.0),
    22: (0.0, 8.01595e-06, -8.05336e-09, 5.03912e-11, 0.0),
    25: (0.906819, -4.80133e-06, -6.31428e-09, -2.28939e-11, 0.0),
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
