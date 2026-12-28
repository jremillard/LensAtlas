"""US12386162B2/example-7: camera lens, 13 elements, 51.6 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 51.6 / 1.85
HALF_FIELD = 23.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-45.97401, 3.464, (1.6727, 32.2)),  # 1
    (49.6107, 3.386, (1.94595, 18)),
    (104.71966, 2.977, None),
    (-171.07801, 4.99, (1.72916, 54.6)),
    (-45.04067, 0.2, None),  # 5
    (34.58722, 0.1, (1.56093, 36.6)),
    (35.08925, 6.046, (1.804, 46.6)),
    (271.36284, 0.2, None),
    (30.75373, 7.301, (1.59319, 67.9)),
    (-109.57751, 1.5, (1.64769, 33.7)),  # 10
    (21.09749, 5.107, None),
    (0.0, 10.322, None),  # 12: stop
    (0.0, 2.7, None),
    (-23.42611, 1.1, (1.64769, 33.7)),
    (1293.8389, 0.2, None),  # 15
    (96.25206, 5.0, (1.77377, 47.2)),
    (-33.63182, 2.984, None),
    (-84.68095, 6.4, (1.49782, 82.6)),
    (-24.24361, 5.645, None),
    (-198.33414, 2.923, (1.94595, 18)),  # 20
    (-66.60448, 2.0, (1.64769, 33.7)),
    (-1255.7268, 2.962, None),
    (-53.07631, 2.0, (1.64769, 33.7)),
    (0.0, 10.5, None),
    (0.0, 1.6, (1.5168, 64.1)),  # 25
    (0.0, 0.999, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -9.44039e-07, -7.11276e-10, 1.77477e-12, -1.4909e-15),
    16: (0.0, -7.09863e-07, 1.39281e-08, -7.11118e-11, -9.85203e-14),
    17: (0.0, 1.29e-05, 1.77e-08, 4.64016e-11, -4.30856e-13),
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
# From surface 24.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[23:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
