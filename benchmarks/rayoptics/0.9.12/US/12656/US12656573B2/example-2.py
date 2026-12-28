"""US12656573B2/example-2: camera lens, 7 elements, 12.4 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 12.4 / 1.3
HALF_FIELD = 32.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-13.635, 1.0, (1.6393, 44.9)),  # 1
    (99.154, 0.39, None),
    (13.334, 3.34, (1.85135, 40.1)),
    (-28.879, 1.16, None),
    (0.0, -0.16, None),  # 5: stop
    (18.082, 2.64, (1.834, 37.2)),
    (-19.812, 0.49, (1.95906, 17.5)),
    (16.122, 1.2, None),
    (22.99, 0.49, (1.51742, 52.4)),
    (12.198, 3.91, (1.95375, 32.3)),  # 10
    (-69.042, 4.46, None),
    (58.2, 1.2, (1.6356, 23.9)),
    (10.051, 0.79, None),
    (0.0, 1.0, (1.51633, 64.1)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -9.4996e-05, 8.85709e-08, 8.38781e-09, 0.0, 0.0),
    4: (0.0, 5.89387e-05, 2.33112e-08, 1.02643e-08, 0.0, 0.0),
    12: (0.0, -4.66496e-03, 1.73987e-04, -7.91841e-06, 2.13902e-07, -2.31797e-09),
    13: (0.0, -3.43721e-03, 1.12362e-04, -2.98646e-06, 4.53813e-08, -2.87945e-10),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
