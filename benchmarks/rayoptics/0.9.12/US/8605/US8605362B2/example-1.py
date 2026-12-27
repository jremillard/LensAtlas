"""US8605362B2/example-1: camera lens, 20 elements, 10.3 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 10.3 / 4.6
HALF_FIELD = 39.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (74.1356, 1.8, (1.85026, 32.35)),  # 1
    (36.0351, 7.0, (1.49782, 82.51)),
    (3038.1597, 0.1, None),
    (36.3362, 5.0, (1.729157, 54.66)),
    (170.0064, 0.8, None),  # 5
    (159.7676, 1.0, (1.816, 46.62)),
    (11.1111, 5.757, None),
    (-57.3031, 0.8, (1.816, 46.62)),
    (32.0791, 0.202, None),
    (18.8298, 4.0, (1.84666, 23.78)),  # 10
    (-127.9381, 0.317, None),
    (-90.0599, 1.0, (1.816, 46.62)),
    (41.7316, 28.052, None),
    (22.5107, 0.8, (1.834, 37.16)),
    (12.0861, 2.5, (1.603001, 65.46)),  # 15
    (-69.171, 1.0, None),
    (864.1596, 1.0, (1.85026, 32.35)),
    (16.8557, 2.2, (1.603001, 65.46)),
    (-47.4738, 0.1, None),
    (24.2921, 1.8, (1.729157, 54.66)),  # 20
    (-67.1681, 1.0, None),
    (0.0, 0.855, None),  # 22: stop
    (-43.6868, 0.8, (1.834807, 42.72)),
    (22.6901, 0.8, None),
    (-25.0831, 0.8, (1.834807, 42.72)),  # 25
    (11.71, 1.8, (1.84666, 23.78)),
    (-48.7106, 16.081, None),
    (24.1884, 2.5, (1.49782, 82.51)),
    (-58.4609, 0.2, None),
    (40.9485, 1.0, (1.834807, 42.72)),  # 30
    (15.4156, 3.5, (1.49782, 82.51)),
    (-46.0872, 8.564, None),
    (28.3973, 2.5, (1.49782, 82.51)),
    (-123.1319, 3.765, None),
    (-20.5259, 1.0, (1.84666, 23.78)),  # 35
    (-54.7499, 18.286681, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-21.0, 4.26826e-06, -9.97395e-09, 1.52813e-11, -3.70867e-14),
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
