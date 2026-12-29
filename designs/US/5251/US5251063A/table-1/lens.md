# Three-element infrared lens, 3.4 to 5.2 um

- lens: US5251063A/table-1
- source: US5251063A
- example: Table 1 (FIG. 1)
- type: infrared lens
- elements: 3
- surfaces: sphere, even asphere
- materials: silicon, germanium
- configurations: 1
- object: infinity
- focal_length_mm: 91.196
- f_number: 1.783
- half_field_deg: 2.828
- wavelength_um: 3.4 to 5.2
- reading: AI

## Description

A fast lens for a mid-infrared seeker or camera. A silicon front lens and a germanium lens behind
it form a color-corrected pair, and a silicon meniscus near the image flattens the field. The front of
each lens is aspheric. The lens is nearly diffraction limited, and the patent prints the Strehl
ratio at three wavelengths and three field positions, which is rare. That makes it a good test
of wavefront calculations.

![FIG. 1](../figures/fig-1.png)

![FIG. 5, the MTF](../figures/fig-5.png)

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Asphere: z = (r²/R) / (1 + sqrt(1 - (1+K) r²/R²)) + A4 r⁴ + A6 r⁶.

## System

- Object at infinity.
- Stop: surface 1. It is surface 2 of the patent, the front lens.
- Entrance pupil diameter 51.153538. The patent prints the radius, 25.576769.
- Fields, field angle in deg, in y: 0, 1.98, 2.828. The patent calls them FOB 0, 0.7 and 1.
- Wavelengths: 4.3, 3.4, 5.2 um. The main one is 4.3 um. For the MTF their weights are 1, 0.5 and
  0.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.775 | 5.7 | silicon | stop, asphere |
| 2 | 362.56 | 9.8 | air |  |
| 3 | -115.48 | 4.3 | germanium | asphere |
| 4 | -296.4 | 40.0 | air |  |
| 5 | 39.525 | 5.0 | silicon | asphere |
| 6 | 40.973 | 41.47915 | air | to the image |

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -1.260288 | -2.10940E-08 | -4.82038E-11 |
| 3 | -12.095072 | 2.05607E-07 | -3.62017E-11 |
| 5 | -0.984138 | 8.95639E-07 | -2.08363E-11 |

| material | 4.3 um | 3.4 um | 5.2 um |
|---|---|---|---|
| silicon | 3.424332 | 3.429186 | 3.421818 |
| germanium | 4.0214 | 4.034114 | 4.014581 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | 4.3 um | 91.196 | mm | 0.01 | printed | Table 1A |
| fno | focal length over pupil diameter | 4.3 um | 1.783 |  | 0.001 | printed | Table 1A |
| strehl_43_0 | Strehl ratio | 4.3 um, 0 deg | 0.985 |  | 0.015 | printed | Table 1A |
| strehl_34_0 | Strehl ratio | 3.4 um, 0 deg | 0.988 |  | 0.015 | printed | Table 1A |
| strehl_52_0 | Strehl ratio | 5.2 um, 0 deg | 0.991 |  | 0.015 | printed | Table 1A |
| strehl_43_70 | Strehl ratio | 4.3 um, 1.98 deg | 0.995 |  | 0.015 | printed | Table 1A |
| strehl_34_70 | Strehl ratio | 3.4 um, 1.98 deg | 0.956 |  | 0.015 | printed | Table 1A |
| strehl_52_70 | Strehl ratio | 5.2 um, 1.98 deg | 0.996 |  | 0.015 | printed | Table 1A |
| strehl_43_100 | Strehl ratio | 4.3 um, 2.828 deg | 0.991 |  | 0.015 | printed | Table 1A |
| strehl_34_100 | Strehl ratio | 3.4 um, 2.828 deg | 0.917 |  | 0.015 | printed | Table 1A |
| strehl_52_100 | Strehl ratio | 5.2 um, 2.828 deg | 0.993 |  | 0.015 | printed | Table 1A |
| mtf20 | polychromatic diffraction MTF | 20 cycles/mm, 0 deg | 0.79 |  | 0.02 | plot | FIG. 5 |
| mtf50 | polychromatic diffraction MTF | 50 cycles/mm, 0 deg | 0.5 |  | 0.02 | plot | FIG. 5 |
| mtf80 | polychromatic diffraction MTF | 80 cycles/mm, 0 deg | 0.26 |  | 0.02 | plot | FIG. 5 |
| mtf100 | polychromatic diffraction MTF | 100 cycles/mm, 0 deg | 0.13 |  | 0.02 | plot | FIG. 5 |

The curve is in `curves/mtf.csv`.

## Printed but not compared

- Airy diameter: it follows from the wavelength and the F-number.
- Diameters and path differences for 95% of the rays: they depend on which rays were traced.
- FIG. 4 and FIG. 6: spot diagrams and point images without numbers.

## Notes

- In FIG. 5 the lines for the three field positions nearly coincide. The values are for all of
  them, and only the axis is compared.
- A second AI compared the numbers with the source and found no mistake.
