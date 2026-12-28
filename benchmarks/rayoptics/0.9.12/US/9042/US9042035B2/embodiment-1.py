"""US9042035B2/embodiment-1: miniature camera lens, 5 elements, 7.501 mm, f/1.87. RayOptics 0.9.12.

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
EPD = 7.501 / 1.87
HALF_FIELD = 33.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.1, 1.54, (1.53113, 55.75)),  # 1
    (-27.74, 0.0, None),
    (0.0, 0.451, None),  # 3: stop
    (-6.112, 0.6, (1.65055, 21.53)),
    (-150.0, 0.596, None),  # 5
    (3.342, 0.83, (1.53113, 55.75)),
    (4.864, 0.825, None),
    (-17.773, 1.4, (1.53113, 55.75)),
    (-2.22, 0.578, None),
    (-80.323, 0.6, (1.53113, 55.75)),  # 10
    (1.988, 0.58, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.453e-03, -6.6e-04, 1.49e-04, -4.93e-05, 0.0),
    2: (0.0, -3.742e-03, -6.4e-04, -4.103e-04, 5.289e-05, 0.0),
    4: (0.0, 5.932e-03, -8.339e-04, -5.829e-04, 1.183e-04, 0.0),
    5: (0.0, -2.38e-03, 1.889e-03, -5.921e-04, 6.452e-05, 0.0),
    6: (0.0, -1.77e-02, 8.48e-04, -1.08e-04, -4.34e-06, 0.0),
    7: (0.0, -2.625e-03, -2.52e-03, 3.209e-04, -3.026e-05, 0.0),
    8: (0.0, 8.875e-03, -1.569e-03, -1.122e-04, -5.645e-06, 0.0),
    9: (-6.04, -8.283e-03, 3.113e-03, -7.163e-04, 4.476e-05, 0.0),
    10: (0.000066, -2.73e-02, 2.464e-03, -3.368e-04, 1.687e-05, 0.0),
    11: (-6.731, -1.562e-02, 1.476e-03, -1.22e-04, 4.887e-06, -7.65e-08),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
