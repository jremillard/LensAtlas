"""US9678312B2/example-3: wide-angle lens, 7 elements, 2.98 mm, f/1.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.98 / 1.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (99.7615, 0.75, (1.7725, 49.6)),  # 1
    (3.8131, 3.3532, None),
    (20.2374, 1.7159, (1.95906, 17.47)),
    (-22.9079, 0.6577, None),
    (214.5376, 2.827, (1.6968, 55.53)),  # 5
    (-7.429, 0.15, None),
    (0.0, 0.5, None),  # 7: stop
    (-6.1283, 0.85, (1.95906, 17.47)),
    (26.5296, 0.4002, None),
    (-136.1837, 2.1922, (1.8061, 40.93)),  # 10
    (-5.1997, 0.11, None),
    (6.1283, 3.7129, (1.62299, 58.16)),
    (-7.7491, 1.331, None),
    (-4.8529, 0.7, (1.84666, 23.78)),
    (-22.7951, 1.006, None),  # 15
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    10: (0.0, 2.5903985e-03, -1.0552434e-02, 9.4244248e-03, -6.4904879e-03, 2.0006832e-03, -3.7284039e-04, 2.9666995e-04, -2.1270812e-04, 4.4707931e-05),
    11: (0.0, 1.6673551e-03, -4.6057934e-03, 4.1186081e-03, -2.3488634e-03, 4.1564402e-04, 1.018021e-04, -2.9795017e-05, -1.2731743e-05, 3.4597527e-06),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))
