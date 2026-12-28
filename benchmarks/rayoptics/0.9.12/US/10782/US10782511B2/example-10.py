"""US10782511B2/example-10: two-element wide-angle endoscope objective. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr.wideangle import find_real_enp

D_NM = 587.5618
OBJECT_DISTANCE = 20.0
HALF_FIELD = 45.0

ROWS = [  # radius (0 is flat), thickness, glass, then K
    (0.0, 0.18, (1.7682, 71.79)),
    (0.25, 0.09, None),
    (0.0, 0.01, None),
    (0.0, 0.25, (1.521, 65.13)),
    (0.0, 0.01, None),
    (0.0, 0.02, None),
    (0.633, 0.37, (1.6779, 54.89)),
    (-0.3005, 0.2054, None, -1.8984),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, -0.033089, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=0.265 / 3.79)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT_DISTANCE
for i, (radius, thickness, glass, *conic) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if i == 6:
        sm.set_stop()
    if conic:
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(r=radius, cc=conic[0], coefs=[0.0])
opm.update_model()

# find_real_enp traces the chief ray that leaves the object at the half field angle. trace_base
# would start at a point of the near object that belongs to the paraxial entrance pupil: another
# angle.
fld = osp["fov"].fields[1]
_, result = find_real_enp(opm, sm.stop_surface, fld, D_NM)
ray = result.pkg.ray
out = {"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": abs(float(ray[-1][0][1]))}
print(json.dumps(out))
