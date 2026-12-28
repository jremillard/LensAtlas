"""US7692874B2/example-4: miniature camera lens, 3 elements, 3.77 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.77 / 2.8
HALF_FIELD = 36.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.1, None),  # 1: stop
    (3.076, 1.11, (1.53071, 55.69)),
    (-1.651, 0.42, None),
    (-0.838, 0.8, (1.63259, 23.27)),
    (-1.568, 0.4, None),  # 5
    (3.271, 1.39, (1.53071, 55.69)),
    (2.771, 0.74, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.561, -4.45188e-02, -2.78685e-02, -4.80497e-02, 0.0),
    3: (-1.11, -7.35754e-02, -2.18139e-03, 8.64574e-03, -1.50468e-02),
    4: (-0.906, 1.4087e-01, 1.10717e-01, -7.36659e-02, 1.76769e-02),
    5: (-0.424, 6.85954e-02, 5.20628e-02, -1.17039e-02, 1.12392e-03),
    6: (-15.009, -1.96223e-02, -7.6026e-03, 3.02406e-03, -7.56075e-04),
    7: (-2.04, -4.50247e-02, 6.82918e-03, -1.05009e-03, 3.98509e-05),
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
# From surface 7, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[6:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
