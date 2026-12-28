"""US12724252B2/example-5: wide-angle lens, 9 elements, 18.4 mm, f/5.71. RayOptics 0.9.12.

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
EPD = 18.4 / 5.71
HALF_FIELD = 49.998

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-281.384, 1.0, (1.72916, 54.61)),  # 1
    (9.554, 0.05, (1.56093, 36.64)),
    (6.796, 2.869, None),
    (13.179, 2.3, (1.90265, 35.72)),
    (35.513, 8.428, None),  # 5
    (0.0, 1.0, None),
    (0.0, 0.7, None),  # 7: stop
    (6.899, 3.043, (1.496997, 81.61)),
    (-42.666, 0.476, None),
    (15.768, 1.421, (1.531131, 55.75)),  # 10
    (16.691, 0.7, None),
    (-25.255, 2.16, (1.496997, 81.61)),
    (-6.778, 0.9, (1.882023, 37.22)),
    (-20.575, 7.745, None),
    (-10.893, 1.2, (1.882023, 37.22)),  # 15
    (-15.024, 4.127, None),
    (111.885, 2.987, (1.95375, 32.33)),
    (-182.14, 8.598791, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.52, -7.8376e-05, -1.0021e-06, 4.2191e-09, -2.0788e-10),
    10: (0.0, -5.5094e-04, -3.036e-06, 6.0886e-08, 3.2465e-08),
    11: (0.0, -8.356e-04, -8.8381e-06, 1.6661e-07, 7.8627e-08),
    14: (0.0, 5.8322e-04, 1.2048e-05, 2.4869e-07, -1.0244e-08),
    15: (0.0, 3.4821e-04, -2.5826e-06, 1.3777e-08, -1.0716e-10),
    16: (0.0, 3.0694e-04, -2.1817e-06, 4.7344e-09, -5.5702e-12),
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
