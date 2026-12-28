"""US12007538B2/example-4: camera lens, 15 elements, 34.99 mm, f/1.42. RayOptics 0.9.12.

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
EPD = 34.99 / 1.42
HALF_FIELD = 31.73

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (96.481, 1.8, (1.56104, 67.5)),  # 1
    (27.165, 7.96, None),
    (85.118, 6.37, (1.98382, 23.2)),
    (-79.575, 1.5, (1.70805, 23.1)),
    (200.0, 5.0, None),  # 5
    (-53.905, 1.5, (1.75783, 21.3)),
    (4005.431, 5.0, None),
    (-346.838, 5.0, (1.8135, 41)),
    (-55.152, 7.79, None),
    (-35.679, 2.0, (1.60804, 34.7)),  # 10
    (57.096, 8.94, (1.72164, 55)),
    (-48.302, 5.0, None),
    (0.0, 1.5, None),  # 13: stop
    (38.259, 7.9, (1.72916, 54.7)),
    (-297.694, 0.1, None),  # 15
    (41.058, 2.51, (1.95906, 17.5)),
    (46.349, 1.5, (1.95097, 23.6)),
    (36.525, 13.68, None),
    (-24.299, 1.92, (1.79648, 23.4)),
    (-334.89, 0.1, None),  # 20
    (96.418, 7.0, (1.89042, 34.5)),
    (-25.452, 2.0, None),
    (-46.469, 6.0, (1.48874, 79.6)),
    (-27.438, 0.1, None),
    (-62.014, 1.5, (2.0009, 28.6)),  # 25
    (168.826, 4.41, None),
    (-69.131, 2.0, (1.99637, 28.1)),
    (-99.997, 9.0, None),
    (0.0, 1.6, (1.51633, 64.1)),
    (0.0, 1.0, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0697036, 2.89112e-06, 1.10152e-09, 4.71797e-12, -8.51459e-15),
    18: (-0.219174, 4.88411e-06, 8.32575e-09, 3.36589e-11, 6.01223e-14),
    21: (0.0, -4.89034e-06, 2.32513e-08, -3.72112e-11, 3.61493e-14),
    22: (0.0, 1.13629e-05, 2.14897e-09, 2.60152e-11, 0.0),
    25: (0.906819, -1.12883e-05, -1.68567e-08, -5.89874e-11, 0.0),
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[27:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
