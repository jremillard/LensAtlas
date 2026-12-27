"""US11442245B2/example-3: camera lens, 9 elements, 48.57 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 48.57 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (53.722, 1.02, (1.64769, 33.79)),  # 1
    (14.54, 2.7, (1.83481, 42.74)),
    (87.028, 2.16, None),
    (0.0, 6.5, None),  # 4: stop
    (-29.348, 1.01, (1.62588, 35.7)),  # 5
    (22.628, 3.64, (1.883, 40.76)),
    (-32.956, 1.32, None),
    (-17.604, 1.28, (1.51742, 52.43)),
    (52.479, 5.06, (1.60311, 60.64)),
    (-19.273, 2.15, None),  # 10
    (-22.071, 1.61, (1.774, 49.6)),
    (-24.835, 4.51, None),
    (-23.152, 1.0, (1.80518, 25.42)),
    (-90.743, 4.07, None),
    (0.0, 4.29, (2.0509, 26.94)),  # 15
    (-71.873, 18.77, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.071297, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    11: (0.0, 6.4943249e-05, -1.1316437e-05, 1.0562362e-06, 4.8187085e-08, -4.6652975e-09, -3.6812189e-10, -1.6814738e-11, 2.0048613e-12, 1.8249796e-13, 4.42727e-15, -2.8190079e-16, 1.0453267e-16, -1.6007201e-17, -3.0480296e-18, 3.8315701e-19, -8.8242004e-21, -4.4275403e-23),
    12: (0.0, 8.8316681e-05, -1.4934527e-05, 1.7065143e-06, 1.218642e-08, -5.9791746e-09, -3.7924329e-10, 8.3620621e-12, 2.0028923e-12, 2.1356201e-13, 5.5988897e-15, -8.752858e-16, -1.644287e-16, -5.4791889e-18, -2.7245624e-20, -1.6842696e-20, 2.6378867e-20, -1.4787612e-21),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))
