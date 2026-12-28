"""US6423969B1/table-1: dual-band infrared objective. RayOptics 0.9.12."""

import json
import math

from opticalglass.opticalmedium import InterpolatedMedium
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

EPD = 95.25


def material(name, n10, n9, n11):
    return InterpolatedMedium(name, pairs=[(9000.0, n9), (10000.0, n10), (11000.0, n11)])


ZNS = material("ZNS_BROAD", 2.200833, 2.212892, 2.186965)
ZNSE = material("ZNSE", 2.406485, 2.412209, 2.400068)
GAAS = material("GAAS", 3.277944, 3.282937, 3.272502)

ASPHERES = {  # A4, A6, A8, A10
    2: (-1.547745221474695e-08, -1.5075369454960829e-12, -1.160279912206889e-16,
        -1.5259874964288014e-20),
    8: (6.014024232772876e-08, 3.1706127414934025e-12, 1.085911922938822e-15,
        -6.577344638210474e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, material
    (185.0898, 8.382, ZNS),
    (117.872256, 1.662176, None),
    (130.6576, 24.892, ZNSE),
    (-854.9132, 1.288796, None),
    (-540.385, 7.112, GAAS),
    (854.9132, 108.458, None),
    (540.385, 7.62, ZNS),
    (179.2478, 5.588, None),
    (130.6576, 13.335, ZNSE),
    (0.0, 5.5118, None),
    (55.9562, 5.715, GAAS),
    (48.4886, 25.832562, None),
    (0.0, 2.032, ZNSE),
    (0.0, 2.54, None),
    (0.0, 63.5, None),  # stop
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=2.8, flds=[0.0, 1.96, 2.8])
osp["wvls"] = WvlSpec([(10000.0, 1.0), (9000.0, 1.0), (11000.0, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, medium) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *([medium] if medium else [])])
    if i in ASPHERES:
        sm.ifcs[i].profile = EvenPolynomial(r=radius, coefs=[0.0, *ASPHERES[i]])  # from r^2
    if i == 15:
        sm.set_stop()
opm.update_model()

fod = opm["analysis_results"]["parax_data"].fod
focal = fod.efl
height = focal * math.tan(math.radians(2.8))  # Gaussian image height
out = {"f": focal, "f_table": focal, "bf": fod.bfl, "ih": height, "fno": focal / EPD}
print(json.dumps(out))
