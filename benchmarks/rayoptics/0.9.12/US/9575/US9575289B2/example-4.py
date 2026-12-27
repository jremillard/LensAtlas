"""US9575289B2/example-4: miniature camera lens, 5 elements, 3.987 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.987 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.44433, 0.722, (1.544, 55.9)),  # 1
    (-11.53962, -0.017, None),
    (0.0, 0.089, None),  # 3: stop
    (-11.74928, 0.17, (1.634, 23.8)),
    (3.40094, 0.564, None),  # 5
    (16.60964, 0.194, (1.634, 23.8)),
    (10.21639, 0.312, None),
    (-3.06261, 0.77, (1.544, 55.9)),
    (-1.12392, 0.339, None),
    (-5.96488, 0.638, (1.535, 56.3)),  # 10
    (1.67163, 0.347, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.301, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.983025, 2.1144277e-01, -1.5985666e-01, 1.6543232e-01, -1.0006688e-01, 2.0147548e-02, -1.4515007e-02, 4.5597603e-03),
    2: (-624.9762, -7.4987926e-03, 4.0209497e-02, -1.4460658e-01, 2.8882759e-01, -3.2602558e-01, 1.3518664e-01, -2.1011903e-02),
    4: (-201.0899, 3.3637918e-02, 3.6498894e-02, 1.8525655e-01, -6.2250114e-01, 8.3042623e-01, -3.9547851e-01, -1.5751736e-03),
    5: (-9.685531, 6.0014643e-02, 5.2736071e-02, 1.7518929e-01, -2.8285203e-01, 2.4906649e-01, -6.9439875e-02, 3.3110032e-02),
    6: (-1705.663, -2.7053758e-01, -1.7273625e-01, 2.2019251e-01, -2.5632464e-01, 1.9502461e-01, 3.6341474e-03, 1.5251735e-02),
    7: (-568.4197, -2.1263794e-01, -9.6350801e-02, 1.0435177e-01, -2.8099038e-02, 3.1153821e-02, -3.1496613e-03, -1.4075313e-03),
    8: (5.058541, -3.49394e-03, 3.1212838e-02, -1.5135765e-01, 2.0093158e-01, -1.0432419e-01, 1.9114192e-02, 2.6970775e-04),
    9: (-3.90392, -1.3929282e-01, 1.1492849e-01, -9.9465152e-02, 4.7404386e-02, -8.3952823e-03, 9.2404116e-05, -3.0115262e-05),
    10: (-49.77346, -6.0625735e-02, -7.020377e-03, 1.0750296e-02, -1.120038e-03, -2.1351911e-04, 1.5037617e-05, 2.9012945e-06),
    11: (-7.957944, -5.7178891e-02, 1.7590357e-02, -5.8838015e-03, 1.177015e-03, -1.2412733e-04, 4.4139992e-06, 1.3509229e-07),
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
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
