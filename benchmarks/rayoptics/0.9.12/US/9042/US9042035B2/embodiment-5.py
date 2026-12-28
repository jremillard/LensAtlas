"""US9042035B2/embodiment-5: miniature camera lens, 5 elements, 7.489 mm, f/1.87. RayOptics 0.9.12.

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
EPD = 7.489 / 1.87
HALF_FIELD = 33.31

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.07, 1.55, (1.53113, 55.75)),  # 1
    (-24.314, 0.0, None),
    (0.0, 0.444, None),  # 3: stop
    (-6.563, 0.6, (1.65055, 21.53)),
    (-600.0, 0.62, None),  # 5
    (3.654, 0.79, (1.53113, 55.75)),
    (4.698, 0.693, None),
    (-25.676, 1.47, (1.53113, 55.75)),
    (-2.294, 0.652, None),
    (-107.285, 0.6, (1.53113, 55.75)),  # 10
    (2.057, 0.581, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.366e-03, -6.384e-04, 1.608e-04, -5.272e-05, 0.0),
    2: (0.0, -3.655e-03, -5.715e-04, -4.131e-04, 5.144e-05, 0.0),
    4: (0.0, 4.826e-03, -8.496e-04, -5.772e-04, 1.218e-04, 0.0),
    5: (0.0, -1.689e-03, 1.579e-03, -5.909e-04, 7.184e-05, 0.0),
    6: (0.0, -1.816e-02, 6.623e-04, -7.566e-05, -7.125e-06, 0.0),
    7: (0.0, -4.732e-03, -2.556e-03, 3.243e-04, -3.192e-05, 0.0),
    8: (0.0, 9.497e-03, -1.639e-03, -1.331e-04, -1.866e-06, 0.0),
    9: (-5.975, -8.912e-03, 3.28e-03, -7.437e-04, 4.725e-05, 0.0),
    10: (0.0001549, -2.677e-02, 2.463e-03, -3.603e-04, 1.855e-05, 0.0),
    11: (-6.569, -1.522e-02, 1.412e-03, -1.186e-04, 4.749e-06, -7.443e-08),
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
