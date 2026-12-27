"""US8400719B2/example-3: camera lens, 9 elements, 17 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 17 / 1.75
HALF_FIELD = 33.0735

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.3395, 1.6123, (1.84666, 23.8)),  # 1
    (24.1201, 0.2, None),
    (12.5479, 1.0, (1.48749, 70.4)),
    (8.2559, 5.3521, None),
    (0.0, 3.6896, None),  # 5: stop
    (-8.0655, 0.7, (1.73931, 27.4)),
    (61.9723, 0.01, (1.56732, 42.8)),
    (61.9723, 2.6695, (1.883, 40.8)),
    (-13.0614, 0.2, None),
    (19.9669, 4.4404, (1.883, 40.8)),  # 10
    (-14.4376, 0.01, (1.56732, 42.8)),
    (-14.4376, 0.7, (1.66436, 31.6)),
    (14.7839, 1.2362, None),
    (26.4799, 2.6807, (1.81195, 45.6)),
    (-35.9083, 16.499101, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -5.46482e-06, -1.05369e-07, 1.74342e-10),
    14: (0.0, 5.33899e-05, 4.21138e-07, 8.84863e-09),
    15: (-1.03675, 1.18333e-04, 2.68454e-07, 1.96446e-08),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
