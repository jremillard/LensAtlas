"""US9625689B2/example-7: camera lens, 15 elements, 30.87 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 30.87 / 1.45
HALF_FIELD = 35.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.0, 2.4, (1.741, 52.67)),  # 1
    (30.057, 11.01, None),
    (296.733, 2.1, (1.7725, 49.6)),
    (47.966, 0.2, (1.55389, 38.09)),
    (42.169, 7.57, None),  # 5
    (-26631.0, 6.84, (1.744, 44.78)),
    (-46.891, 1.3, (1.52599, 53.31)),
    (-139.643, 0.2, None),
    (63.943, 5.5, (1.74806, 50)),
    (5875.968, 5.1, None),  # 10
    (-80.793, 1.3, (1.48749, 70.4)),
    (51.576, 3.05, (1.834, 37.16)),
    (111.029, 6.39, None),
    (39.561, 4.26, (1.6968, 55.52)),
    (122.864, 0.2, None),  # 15
    (38.831, 6.04, (1.6968, 55.52)),
    (-152.489, 0.2, None),
    (214.322, 1.45, (1.61266, 44.46)),
    (24.78, 5.0, None),
    (0.0, 5.07, None),  # 20: stop
    (-23.877, 1.3, (1.78472, 25.68)),
    (40.125, 6.0, (1.7725, 49.6)),
    (-68.316, 2.73, None),
    (270.446, 6.0, (1.755, 52.31)),
    (-43.519, 0.2, None),  # 25
    (-92.358, 5.31, (1.7725, 49.61)),
    (-35.52, 38.319551, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.6789, -4.8179e-07, -9.7831e-10, 1.7375e-13),
    23: (-31.5232, 1.7006e-06, 4.1941e-08, -5.8962e-11),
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
