"""US12656573B2/example-3: camera lens, 8 elements, 12.2 mm, f/1.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 12.2 / 1.37
HALF_FIELD = 33.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-50.102, 1.1, (1.85135, 40.1)),  # 1
    (60.435, 2.82, None),
    (-43.713, 0.44, (1.69895, 30.1)),
    (9.812, 4.2, (1.834, 37.2)),
    (-26.101, 1.24, None),  # 5
    (0.0, -0.46, None),  # 6: stop
    (34.752, 3.25, (1.85135, 40.1)),
    (-15.201, 0.1, None),
    (11.387, 2.8, (1.834, 37.2)),
    (69.014, 0.46, (1.95906, 17.5)),  # 10
    (7.552, 3.6, None),
    (-23.007, 2.15, (1.69895, 30.1)),
    (-12.236, 2.19, None),
    (20.283, 1.1, (1.5311, 55.9)),
    (8.129, 1.08, None),  # 15
    (0.0, 1.0, (1.51633, 64.1)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 7.6292e-04, -1.51293e-05, 1.1581e-07, -8.03081e-10, 0.0),
    2: (0.0, 1.08116e-03, -9.48912e-06, 6.59401e-08, 0.0, 0.0),
    7: (0.0, -4.96708e-05, -5.81139e-07, 8.30871e-09, -1.26619e-10, 0.0),
    8: (0.0, 5.56396e-06, -2.06162e-08, 4.56601e-10, 0.0, 0.0),
    14: (0.0, -3.77565e-03, 7.45432e-05, -1.07369e-06, 5.61779e-09, 0.0),
    15: (0.0, -3.98006e-03, 9.25568e-05, -2.12771e-06, 2.98794e-08, -2.01103e-10),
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
