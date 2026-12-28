"""US11460676B2/example-7: eight-element endoscope objective, object at 18 mm. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr.wideangle import find_real_enp

E_NM = 546.074
HALF_FIELD = 70.5
EPD = 1.174 / 4.32
OBJECT = 18.0

ROWS = [  # radius (0 is flat), thickness, index at the e line, then K and A4 to A8
    (0.0, 0.4, 1.88815),
    (1.8159, 0.7286, None),
    (0.0, 0.3, 1.523),
    (0.0, 0.2296, None),
    (-4.0271, 0.32, 1.88815),
    (1.465, 0.871, 1.85504),
    (-10.1555, 0.40945, None),
    (2.0287, 0.9794, 1.48915),
    (2.6203, 1.76814, None),
    (0.0, 0.03, None),
    (5.4027, 0.52, 1.68084),
    (-1.1831, 1.0, 1.79196),
    (-13.0433, 0.5564, None),
    (-43.7129, 0.9, 1.68084, 237.0218, -1.49e-02, 1.4311e-03, -6.0966e-04),
    (-1.4349, 0.35, 1.85504),
    (-2.2096, 0.11, None),
    (0.0, 0.2, 1.54617),
    (0.0, 0.16, 1.3786),
    (0.0, 0.22, None),
    (0.0, 7.041, 1.64129),
    (0.0, 0.3194, 1.507),
    (0.0, 0.000173, None),
]  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
osp["wvls"] = WvlSpec([(E_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT
for i, (radius, thickness, index, *shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, index] if index else [radius, thickness])
    if i == 10:
        sm.set_stop()
    if shape:
        conic, *terms = shape
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()

# find_real_enp traces the chief ray that leaves the object at the half field angle. trace_base would
# start at a point of the near object that belongs to the paraxial entrance pupil: another angle.
fld = osp["fov"].fields[1]
_, result = find_real_enp(opm, sm.stop_surface, fld, E_NM)
ray = result.pkg.ray
out = {"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": abs(float(ray[-1][0][1]))}
print(json.dumps(out))
