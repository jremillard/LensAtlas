"""US8605362B2/example-2: camera lens, 19 elements, 10.3 mm, f/4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 10.3 / 4.7
HALF_FIELD = 39.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (93.1619, 1.8, (1.85026, 32.35)),  # 1
    (39.5859, 8.0, (1.49782, 82.51)),
    (-284.0151, 0.1, None),
    (36.554, 5.0, (1.729157, 54.66)),
    (159.4459, 0.8, None),  # 5
    (127.6881, 1.0, (1.816, 46.62)),
    (12.0348, 5.06, None),
    (-49.9978, 0.8, (1.816, 46.62)),
    (29.2932, 0.2, None),
    (18.9882, 4.0, (1.84666, 23.78)),  # 10
    (-37.9737, 0.471, None),
    (-28.9543, 1.0, (1.834807, 42.72)),
    (48.3879, 29.606, None),
    (0.0, 0.0, None),  # 14: stop
    (37.6996, 0.8, (1.834, 37.16)),  # 15
    (17.4219, 2.5, (1.59319, 67.9)),
    (-25.8437, 0.1, None),
    (20.8989, 2.5, (1.518601, 69.97)),
    (-16.6811, 0.8, (1.84666, 23.78)),
    (-31.8438, 0.855, None),  # 20
    (-36.491, 0.8, (1.834807, 42.72)),
    (29.3199, 0.896, None),
    (-27.0631, 0.8, (1.834807, 42.72)),
    (18.2268, 1.8, (1.84666, 23.78)),
    (-34.6409, 18.465, None),  # 25
    (-50.1069, 2.0, (1.49782, 82.51)),
    (-19.1363, 0.2, None),
    (96.2015, 1.0, (1.834807, 42.72)),
    (23.1567, 4.0, (1.49782, 82.51)),
    (-46.1208, 0.211, None),  # 30
    (23.5512, 3.0, (1.49782, 82.51)),
    (-152.9275, 9.791, None),
    (-37.8588, 1.0, (1.84666, 23.78)),
    (-283.7365, 19.325297, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (7.8617, 1.8079e-07, -6.06139e-09, 4.62589e-11, -2.2012e-13),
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
