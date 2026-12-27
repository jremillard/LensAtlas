"""US10983308B2/example-6: camera lens, 4 elements, 3.38 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.38 / 1.99
HALF_FIELD = 36.56

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.5772, 1.0, (1.6393, 44.9)),  # 1
    (2.5907, 4.9, None),
    (0.0, 0.3, None),  # 3: stop
    (3.8221, 4.0, (1.59201, 67)),
    (-6.1818, 0.1, None),  # 5
    (5.1774, 2.0, (1.59349, 67)),
    (-4.4485, 0.1, None),
    (-3.986, 1.5, (1.84666, 23.8)),
    (6.8981, 1.4345, None),
    (0.0, 0.7, (1.5168, 64.1)),  # 10
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-0.140809, -6.95165e-04, 1.01462e-04, 2.86248e-05, -4.81581e-06, -6.73104e-07, 4.45934e-08),
    5: (-9.26963, 8.17404e-04, 4.6616e-04, -5.12519e-05, 2.80953e-05, 9.69853e-07, -6.4677e-07),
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
