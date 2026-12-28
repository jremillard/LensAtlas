"""US9383560B2/example-2: camera lens, 15 elements, 1 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1 / 1.6
HALF_FIELD = 35.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.7293, 0.2492, (1.491, 57.58)),  # 1: stop
    (8.0491, 0.3683, None),
    (3.5056, 0.1402, (1.497, 81.54)),
    (1.7014, 1.0231, None),
    (-4.4204, 0.1194, (1.71736, 29.52)),  # 5
    (4.1701, 2.4528, None),
    (-28.546, 0.3488, (1.7859, 44.2)),
    (-4.8043, 0.2458, None),
    (4.3319, 0.571, (1.804, 46.57)),
    (20.6393, 0.3561, None),  # 10
    (3.7903, 0.3926, (1.7725, 49.6)),
    (-7.7941, 0.1038, (1.56384, 60.67)),
    (5.1239, 0.681, None),
    (-9.1527, 0.0778, (1.713, 53.87)),
    (4.2137, 1.5162, None),  # 15
    (3.6919, 0.0609, (1.80518, 25.42)),
    (2.1901, 0.0886, None),
    (6.0538, 0.1876, (1.7859, 44.2)),
    (-3.7301, 0.1123, None),
    (-1.628, 0.0919, (1.7552, 27.51)),  # 20
    (2.6041, 0.3733, (1.618, 63.33)),
    (-2.4241, 0.2591, None),
    (6.2392, 0.3115, (1.497, 81.54)),
    (-4.0311, 0.0155, None),
    (20.403, 0.1842, (1.80518, 25.42)),  # 25
    (-16.9989, 0.0755, None),
    (11.0876, 0.3075, (1.713, 53.87)),
    (-4.3545, 0.8666, None),
    (0.0, 1.5054, (1.51633, 64.14)),
    (0.0, -0.0, None),  # 30
]

ASPHERES = {  # surface: K, A4, A5, ... A15
    1: (78.5057, 1.2883e-02, -1.74738e-03, -1.38027e-04, -4.41232e-04, 3.54506e-05, -5.08269e-06, 2.4811e-06, -2.47203e-06, 1.4459e-06, -1.65578e-07, -1.26581e-07, -1.92618e-08),
    2: (-1.0301301, 3.3376e-03, 3.20858e-04, -3.22425e-04, -5.09826e-04, -3.02024e-04, 1.49182e-04, -3.7533e-06, -4.31846e-06, 4.29205e-07, -1.67813e-07, 1.59429e-07, -5.33404e-08),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
