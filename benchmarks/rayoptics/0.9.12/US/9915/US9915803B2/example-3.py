"""US9915803B2/example-3: camera lens, 7 elements, 1 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 1 / 2.88
HALF_FIELD = 38.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-27.2331, 0.0654, (1.53172, 48.78)),  # 1
    (0.6131, 0.2945, None),
    (0.6157, 0.1371, (1.795, 45.31)),
    (1.2285, 0.1253, None),
    (0.0, 0.0709, None),  # 5: stop
    (0.7852, 0.1742, (1.883, 40.66)),
    (-1.1215, 0.0327, (1.75211, 25.05)),
    (3.6019, 0.1308, None),
    (-0.5994, 0.0381, (1.69895, 30.13)),
    (0.7386, 0.2002, (1.79952, 42.09)),  # 10
    (-1.0774, 0.0109, None),
    (-1.7584, 0.0817, (1.7905, 45.01)),
    (-1.486, 0.6197, None),
    (0.0, 0.0997, (1.5168, 64.2)),
    (0.0, 0.0801, None),  # 15
    (0.0, 0.0381, (1.5168, 64.2)),
    (0.0, 0.0382, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 1.1761e+00, 3.3115e+00, 2.5924e-01, -8.3866e+00),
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
